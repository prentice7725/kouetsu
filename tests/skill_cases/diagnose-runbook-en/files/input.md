# Restoring the search index

1. Reach out to the on-call engineer and check whether a restore is already running.
2. Stop the indexer, then take a snapshot of the current index and upload it to the `search-backups` bucket.
3. Set the batch size to an appropriate value and start the restore job.
4. The restore should finish in about 20 minutes. If it takes much longer, something may be wrong.
5. Once the job is done, the indexer is restarted and the alias is switched as described in step 7.

The restore usually takes 45 minutes on the production cluster.
