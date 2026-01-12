
FROM docker.1ms.run/ubuntu:22.04

WORKDIR /app

RUN mv /etc/apt/sources.list /etc/apt/sources.list.bak && \
    echo "deb http://mirrors.aliyun.com/ubuntu/ jammy main restricted universe multiverse" > /etc/apt/sources.list && \
    echo "deb http://mirrors.aliyun.com/ubuntu/ jammy-updates main restricted universe multiverse" >> /etc/apt/sources.list && \
    echo "deb http://mirrors.aliyun.com/ubuntu/ jammy-backports main restricted universe multiverse" >> /etc/apt/sources.list && \
    echo "deb http://mirrors.aliyun.com/ubuntu/ jammy-security main restricted universe multiverse" >> /etc/apt/sources.list && \
    apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    python3 \
    python3-pip \
    build-essential \
    cmake \
    && \
    rm -rf /var/lib/apt/lists/*
COPY . /app/


RUN pip3 install --no-cache-dir \
    -i https://pypi.doubanio.com/simple/ \
    --trusted-host pypi.doubanio.com \
    -r data/user_data/requirements.txt

ENTRYPOINT ["bash"]
CMD ["data/code/image.sh"]
