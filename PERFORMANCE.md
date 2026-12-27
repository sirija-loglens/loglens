# Performance Note - Handling Large Log Files

## The problem
A single day of web server logs can be millions of lines (hundreds of MB).
Loading a file like that fully into memory can crash the program or the browser.

## What LogLens does: streaming, not loading
- The file is read *one line at a time* (for line in f), never with .read().
- read_logs() is a Python *generator* (yield), so only one parsed line
  is in memory at any moment. Memory use stays small however big the file is.
- Uploads are saved to a temporary file on disk, then streamed line by line,
  and the temporary file is deleted afterwards.
- Detection uses pre-compiled regex patterns loaded once from signatures.json.
- Attack data is aggregated with counters (by type, IP and hour), so results
  are kept small even when the input is huge.

## Measured results (local laptop)
- Test file: 200,000 log lines
- SQL injection attempts found: 2004
- Brute-force IP found: 198.51.100.9 (2026 failed logins)
- Time taken: about 8.85 seconds

## Limits and future improvements
- The free hosted demo has very little CPU, so very large uploads are slower
  there. Upload size is limited to 200 MB.
- For files of 1 GB or more, an async job queue could be added: upload,
  get a job ID, poll the status, then view the report.
- Parsing could be sped up with multiprocessing.