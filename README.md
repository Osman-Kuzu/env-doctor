# env-doctor

Environment files drift when required names are missing, empty, or added without review.

```text
python doctor.py .env.example .env.sample
```

```text
missing: PORT
empty: TOKEN
unknown: DEBUG
```

## How it works

The command reads two dotenv-style files and compares their key names. It reports keys missing from the actual file, expected keys with empty values, and unexpected keys added to the actual file. It prints names only, so the comparison can be used in a review without exposing the values stored in either file.

## Test

```text
python test_doctor.py
```

The tool uses only the Python standard library and local files.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
