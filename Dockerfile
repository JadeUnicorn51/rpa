FROM mcr.microsoft.com/playwright/python:v1.51.0-jammy

WORKDIR /app

COPY pyproject.toml README.md /app/
COPY src /app/src

RUN pip install --no-cache-dir -e .

ENV RPA_PH_HEADLESS=true

CMD ["rpa-ph", "run", "discover"]
