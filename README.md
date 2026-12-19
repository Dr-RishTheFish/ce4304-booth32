# Signed Booth multiplier

**UT Dallas · CE 4304** &nbsp; / &nbsp; Verilog · Vivado · [Simulation](#simulation) · [RTL](#rtl) · [Reference check](#reference-check)

A 32-bit signed multiplier reuses one add/subtract unit over 32 iterations. The two-bit decision comes from the low multiplier bit and its previous value. The illustration scales the algorithm down to four bits.

![4-BIT TRACE     /     5 × 3 = 15](docs/cover.svg)

## Design notes

A 10 pair subtracts the multiplicand, 01 adds it, and 00 or 11 skips arithmetic. Every iteration ends with an arithmetic right shift. The lab excludes −2³¹ as the multiplicand because its negation does not fit in 32 signed bits.

Vivado reported **113 LUTs and 136 flip-flops**. Under the 10 ns constraint, the reported post-synthesis path had **+3.494 ns** setup slack (11.974 − 8.480 ns).

## Simulation

Multiplier | Multiplicand | Product (hex)
---|---|---
0x00FFFF00 | 0x10000001 | `000FFFF000FFFF00`
0x0F0F0F0F | 0x06060606 | `005AB50F690EB45A`
6 | −7 | `FFFFFFFFFFFFFFD6`
−6 | 7 | `FFFFFFFFFFFFFFD6`
−6 | −7 | `000000000000002A`

[![Vivado behavioral simulation showing signal transitions for the testbench](docs/waveform.png)](docs/waveform.png)

## RTL

[![Elaborated datapath and module connections in Vivado](docs/rtl.png)](docs/rtl.png)

## Reference check

```sh
python3 check.py
```

This Python companion checks the arithmetic for the listed vectors. The measurements and Vivado figures come from my original lab report. The Verilog and testbench are pending, so this script does not rerun the hardware simulation or synthesis.
