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

The command exits with status 1. It compares names and empty values in local files and never prints environment values. It does not load process environment variables.

## Test

```text
python test_doctor.py
```

The tool uses only the Python standard library and local files.

What is not built yet is listed in [ROADMAP.md](ROADMAP.md).
