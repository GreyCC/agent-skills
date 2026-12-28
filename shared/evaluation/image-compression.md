# image compression

Lock test images, crop or padding, channels, range, quality settings and distortion aggregation. Decode each emitted stream. Compute bits per pixel as eight times total bytes divided by original pixel count. Include headers, tables, side information and any per-image adaptation. Report shared model storage separately and state amortisation assumptions.
- Compare actual reconstructed distortion at matched rates or rate at matched distortion. Equal quality knobs are insufficient. Keep entropy estimates separate.
- For BD-rate specify interpolant, common distortion interval, point count and weighting. Inspect monotonicity and report per-image or pooled aggregation. Reject extrapolation and comparisons without overlap.
- Match effort and timing, include the simplest fixed baseline and isolate extra capacity. A PSNR increase at a higher rate alone cannot establish efficiency.
