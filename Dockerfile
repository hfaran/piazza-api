FROM python:3.14-alpine

WORKDIR /piazza

COPY . .

RUN pip install -e .

CMD /bin/sh
