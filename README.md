[readme.md](https://github.com/user-attachments/files/24874967/readme.md)
Project Title:
Hangman Game Using Python Flask and HTML/CSS
Project Description

This project is a web-based Hangman game developed using Python Flask for backend logic and HTML/CSS for the user interface.
The game allows a player to guess a hidden word one letter at a time. The player has a limited number of incorrect guesses. A score system rewards correct guesses and penalizes wrong ones.

The project demonstrates basic concepts of:

Python programming

Web development using Flask

HTML templating with Jinja2

CSS styling

 Objectives:

To develop a simple interactive Hangman game

To apply Python programming concepts in web development

To demonstrate Flask routing and template rendering

To design a user-friendly web interface

Technologies Used:
Technology	Purpose
Python	Game logic
Flask	Web framework
HTML	User interface
CSS	Styling
Jinja2	Template rendering

Project Structure:
hangman_web/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md

 Game Rules:

A random word is selected from a predefined list

The player guesses one letter at a time

Maximum incorrect guesses allowed: 6

Correct guess: +10 points

Wrong guess: -5 points

The game restarts automatically after win or loss
