# Samketan AI Company Lead Deduplicator

Upload a JSON array of new prospects under `leads`. Optionally add records from an earlier batch under `existing`. Each record needs a nonempty `company` string containing a letter or number. Additional fields are preserved in the output, so include only fields you intend to put in your dataset.

The Actor applies Samketan AI’s company-name matching rule. It ignores punctuation, spacing and case, retains the first new record per normalized name in input order and skips companies in the earlier batch. Separate firms with the same normalized name will match. Spelling variants and corporate aliases may require manual review.

Example input: `{"leads":[{"company":"Example Tools"},{"company":"Example Tools."}],"existing":[]}`. Dataset output: `[{"company":"Example Tools"}]`. An empty result means every company matched or the input batch was empty. It performs no external lookups and requires no provider keys.
