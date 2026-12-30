FROM python:3.11-slim
RUN pip install --no-cache-dir numpy==2.3.5 scipy==1.16.3 opencv-python-headless==4.13.0.92
WORKDIR /workspace
COPY assets/ /workspace/assets/
CMD ["sleep", "infinity"]
