## Identifier distance
Problem/Cause: Row numbers introduce meaningless distances.
Correction: Exclude customer_id from the six-feature schema.

## Categorical codes
Problem/Cause: Region codes imply artificial order.
Correction: Keep Region and Channel for context only.

## Changed preprocessing
Problem/Cause: Skipping log or refitting scaler changes coordinates.
Correction: Use the saved fitted pipeline for prediction.

## Automatic k
Problem/Cause: Inertia generally decreases as k increases.
Correction: Compare silhouette, sizes and usable profiles.

## Misleading centre
Problem/Cause: Inverse log centroid is not arithmetic mean.
Correction: Calculate direct group means and medians.

## Unsupported value
Problem/Cause: Spending does not measure campaign profit.
Correction: Collect costs and randomised pilot outcomes.

## Label confusion
Problem/Cause: Cluster numbers can be permuted.
Correction: Compare assignments using ARI.
