FROM python:3.11.6

WORKDIR /app

# copy requirements.txt
COPY requirements.txt /app/

# install packages
RUN pip install -r requirements.txt

RUN pip install langchain-cli
RUN pip install google-api-python-client==2.118.0

EXPOSE 8080

COPY ./ /app

CMD ["langchain", "serve", "--host", "0.0.0.0"]