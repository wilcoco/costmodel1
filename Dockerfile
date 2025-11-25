# Simple container to serve static docs/ via Python HTTP server
FROM python:3.11-slim
WORKDIR /app

# Copy only docs for lightweight image
COPY docs/ ./docs/

# Railway provides PORT env; default to 8080 for local run
ENV PORT=8080
EXPOSE 8080

# Serve docs directory
CMD ["sh", "-c", "python -m http.server ${PORT:-8080} --directory docs"]
