# Advanced investigations
1. Independently derive the S-box entry for 0x53 using GF(2^8) inversion and the affine transform; compare with 0xed.
2. Prove XOR reversibility, then verify inverse ShiftRows and inverse MixColumns using generated states.
3. Compare intermediate states against FIPS 197. Explain column-major indexing.
4. Introduce a deliberate fault in a LOCAL branch (omit MixColumns in round 1). Predict and measure the failing tests; revert the fault.
5. Compare diffusion of AES and a toy XOR-only cipher. Explain why avalanche statistics cannot prove security.
6. Run the Python reference and compare outputs with JavaScript.
7. Run the MCP server locally and record its tool schema and tool results. Explain why tool output is data, not instructions.
8. Run the Ollama reviewer. Independently verify each claim; add one useful regression test without executing generated code blindly.
9. Run the ML experiment. Explain the trivial baseline, dataset limitations, leakage risks and why classification is not key recovery.
10. Submit a pull request with test evidence, a threat model, reproducible commands and a human approval decision.
