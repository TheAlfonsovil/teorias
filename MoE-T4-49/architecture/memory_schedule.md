# Local storage budget and data schedule

All entries are logical FP32 payload sizes unless stated otherwise. The 25%
allowance is a planning margin for alignment/banking/ECC; it does not prove a
physical implementation fits.

## SRAM budget

| Storage | Calculation | Bytes |
|---|---:|---:|
| A ping-pong | 2 x 16 blocks x 16 x 16 x 4 | 32,768 |
| B ping-pong | 2 x 16 blocks x 16 x 16 x 4 | 32,768 |
| X/Y ping-pong | 2 x (X + Y) x 16 x 16 x 4 | 4,096 |
| P ping-pong | 2 x 16 x 16 x 4 | 2,048 |
| C accumulator tile | 16 x 16 x 16 x 4 | 16,384 |
| U/V/W coefficient ROM | 49 x 16 x 3 x 1 byte | 2,352 |
| Scheduler metadata | Planning allocation | 1,024 |
| **Raw logical payload** |  | **91,440** |
| 25% planning margin |  | 22,860 |
| **Payload plus margin** |  | **114,300** |
| Unallocated in 128 KiB target | 131,072 - 114,300 | 16,772 |

The target is 128 KiB. Banking, number of ports, macro aspect ratios, timing,
ECC implementation, and register-vs-SRAM placement remain unclosed. In
particular, the accumulator is shown as a local register/SRAM allocation, not
as a selected memory macro.

## Panel schedule for one 64x64 output tile

| Phase | Reads/writes | Lifetime and overlap |
|---|---|---|
| Initial fill | Read one 64x64 A panel and one 64x64 B panel: 32 KiB total | Fill one A/B buffer pair |
| Panel computation | Transform 16 A and 16 B source blocks; write X/Y locally | Alternate A/B ping-pong slots |
| Rank loop | Produce one 16x16 P tile for each of 49 ranks | Two P slots; consume/reconstruct immediately |
| Reconstruction | Apply W contributions to 16 output blocks | C accumulator remains live across K panels |
| Next K panel | Read next A/B pair while current panel computes | Assumes DMA/compute overlap |
| Final store | Write one 64x64 FP32 C tile: 16 KiB | Only after all K panels complete |

**External temporary-matrix traffic: 0 bytes by schedule.** This does not mean
zero memory traffic: A and B are read and C is written.

## Reload policy and traffic example

The current schedule reloads A and B for every output tile; it does not retain
source panels across neighboring M or N tiles. For Gate+Up with `M_e=512`,
`K=4096`, `N=3072`:

- 8 M tiles x 48 N tiles = 384 output tiles.
- 64 K panels per output tile.
- Input reads: 805,306,368 bytes (768 MiB).
- Final output writes: 6,291,456 bytes (6 MiB).
- Total modeled external traffic: 811,597,824 bytes (774 MiB).
- Temporary X/Y/P writes: 0 bytes.

The modeled 774 MiB external traffic is about 12.5x the 62 MiB unique
A/B/C working-set minimum. A/B reads alone are 768 MiB versus 56 MiB of unique
inputs (about 13.7x), because inputs are reloaded across output tiles. This is
an explicit limitation of the first schedule and a priority for later locality
optimization. No real board bandwidth or DRAM traffic counter has been
measured.
