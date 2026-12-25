FROM python:3.11-slim
RUN pip install --no-cache-dir numpy pillow scipy
WORKDIR /workspace
COPY assets.zip /workspace/assets.zip
RUN python -m zipfile -e /workspace/assets.zip /workspace && rm /workspace/assets.zip
CMD ["sleep", "infinity"]
