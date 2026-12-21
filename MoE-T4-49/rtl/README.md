# RTL status

There is no RTL implementation yet. The architecture and cycle files in
`architecture/` describe a proposed datapath and analytical scheduler only;
they must not be presented as synthesizable hardware or as FPGA/ASIC results.

## Suggested implementation order

1. Implement the 16x16 FP32 MAC array and a single-tile testbench.
2. Implement the U/V transform and W reconstruction vector datapath using the
   pinned factorization JSON as the golden source.
3. Add the two-slot operand/product buffers and rank-ordered scheduler.
4. Add DMA and external-memory test models; assert that X/Y/P never generate
   external writes.
5. Compare cycle traces and outputs against the Python reference before
   synthesis.
6. Synthesize for a named FPGA/board and report resource use, timing closure,
   measured memory bandwidth, and board power separately.

No RTL simulator, synthesis tool, FPGA board, PDK, or physical design flow has
been selected or verified in this project.
