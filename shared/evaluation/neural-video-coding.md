# neural video coding

Freeze sequence IDs, resolution, colour conversion, bit depth, frame count, GOP, intra period, reference structure and refresh policy. Include first frames, headers, motion, residuals and side channels in actual stream bytes. Compare identical content and frame ranges.
- Verify the decoder runs on only the stream and declared shared state. Check frame alignment, state resets and reconstruction drift.
- Compare matched rates and report per-sequence curves. Apply the image protocol for overlap and BD-rate. Profile encode and decode separately with identical timing boundaries.
- Contrast a short sanity clip with prespecified unseen long sequences. With only short clips, restrict findings to that duration. Reject long-term stability claims.
