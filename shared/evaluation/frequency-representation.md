# frequency representation

Specify tensor layout, basis, frequency indexing, scaling, boundary extension, block size and precision. Compare identity, fixed DCT and capacity-matched learnt alternatives where applicable.
- Check impulse, constant, random and near-singular cases. Measure round-trip error before quantisation and after any regularisation. Declare norm, tolerance and input scale in advance.
- Inspect singular values and condition number. Claim energy preservation only under the applicable normalisation and assumptions. Measure energy concentration separately from coding cost.
- Control entropy model, quantisation and transform signalling. Report operation count, memory, runtime and actual rate when making coding claims. A reconstruction failure blocks an invertibility claim.
