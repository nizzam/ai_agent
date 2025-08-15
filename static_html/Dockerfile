FROM python:3.13.4-slim-bullseye

# Update system packages to fix vulnerabilities
RUN apt-get update && apt-get upgrade -y && apt-get clean

WORKDIR /app

COPY ./src .

CMD ["python", "-m", "http.server", "8000"]