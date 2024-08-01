After pull the code from the github,then follow these steps..

Open the folder in your visual studio code.

BACKEND:


1.Open the terminal 
2.Change the directory to the backend project using below command
    cd ./effitime_experts/
3.To run the code follow the below command  
    python manage.py runserver
4.If you change models.py file then follow below commands before run the code
    python manage.py makemigrations
    python manage.py migrate

FRONTEND:

1.Open another terminal
2.Change the directory to the frontend project using below command
    cd ./effitime_experts_frontend/
3.Install the below before start the frontend app
    npm install react-router-dom
    npm install axios
    npm install react-redux
    npm install react-icons
    npm install @fortawesome/react-fontawesome @fortawesome/fontawesome-svg-core @fortawesome/free-solid-svg-icons
4.To run the frontend app follow the below command
    npm start


Admin Database Access

   Username:admin
   Password:dhiya
