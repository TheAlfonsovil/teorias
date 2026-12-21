# MoE-T4-SC1 block diagram

The diagram describes the **proposed** single-cluster datapath. It is not RTL
or a floorplan.

```mermaid
flowchart LR
    EXT["Board DDR4 / external memory"] --> DMA["512-bit DMA interface<br/>100 MHz model"]
    DMA --> AB["A/B ping-pong buffers<br/>32 KiB each"]
    AB --> TE["Transform engine<br/>256 FP32 add/sub lanes"]
    COEF["U/V/W coefficient ROM<br/>2,352 B"] --> TE
    TE --> XY["X/Y ping-pong buffers<br/>4 KiB total"]
    XY --> MAC["16 x 16 FP32 outer-product array<br/>256 MAC lanes"]
    MAC --> PP["P ping-pong buffers<br/>2 KiB total"]
    PP --> RE["W reconstruction / accumulator update<br/>shared vector engine"]
    COEF --> RE
    RE --> C["C accumulator tile<br/>64 x 64 FP32 / 16 KiB"]
    C --> DMA
    DMA --> EXT
    SCHED["Persistent tile/rank/K scheduler"] -. controls .-> DMA
    SCHED -. controls .-> TE
    SCHED -. controls .-> MAC
    SCHED -. controls .-> RE
    SRAM["128 KiB local storage target"] -. contains .-> AB
    SRAM -. contains .-> XY
    SRAM -. contains .-> PP
    SRAM -. contains .-> C
```

## Cluster inventory

| Block | Proposed configuration | Status |
|---|---|---|
| Matrix engine | One 16x16 FP32 outer-product array; 256 MAC/cycle | Analytical target |
| Transform/reconstruction | One shared 256-lane FP32 add/sub engine | Analytical target |
| Scheduler | One persistent rank/tile/K controller | Behavior modeled, not RTL |
| Local storage | 128 KiB logical capacity | Capacity estimate, not SRAM macro |
| Memory interface | 512-bit internal DMA at 100 MHz | Throughput assumption |
| External memory | Board DDR4 example; board not selected | Uncommitted |

Intermediate X, Y, and P tiles remain inside local storage. The only external
matrix writes are final C tiles. A and B panels are still read from external
memory and are reloaded for each output tile in the current schedule.
