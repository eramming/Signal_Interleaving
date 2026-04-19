# Interweaved Ship Signals
Eric Ramming
03/03/2026
Programming Assignment 2

A class project for JHU EP 605.621 Algorithms. Two ships are sending known signals to us. We receive a signal and must decide if it contains an interleaving of the two ships' signals.

## Statement of Integrity
I, Eric Ramming, have prepared this document and or file to the best of my ability without academic misconduct that adheres to the standards and guidelines outlined by my professor and university. I have prepared this work without external resources (large language models, online and offline solutions, and any other resources that can be seen as violating academic dishonesty) unless asked or stated otherwise by my professor. Anything that is seen violating this statement of integrity will result in a score of zero on that work. All external resources are to be cited and referenced. I have also put this work in my own words.

## How to Run
Two options will be presented. The first works if you have Python 3.14 installed locally. The second works otherwise.

### Using Locally Installed Python
Install `pipenv` virtual environment manager. It's just a different flavor of `pip`.

`pip install pipenv`

Install necessary packages using `pipenv`.

`pipenv sync`

Enter your python virtual environment.

`pipenv shell`

Run the script.

`python src/main.py [--save] --[asymptotic] [--debug] [--help]`

All results will be written into "./results". This includes examples, if `--save` is used, and asymptotic plots if `--asymptotic` is used. 

To exit.

`exit` to exit virtual environment

## Using Docker
`docker build -t sig-detector .`

`docker run sig-detector [--save] --[asymptotic] [--debug] [--help]`

If you use the `--save` flag, you will have to manually retreive the file. To do so:

Grab the container id using:

`docker container ls -a`

Then, copy from that container to your local file system. Something like:

`docker cp <your-container-id>:/opt/sig-detector/results/. <your/preferred/local/directory>`

