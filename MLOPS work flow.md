 train the model-> create the model -> coonect to the Fast API's to talk with the Model->Swagger UI(frontend) to collect input from user->  



 # order to install ...
 pip install -r requirements.txt

 # to create routr(path)
 @app.post('/login')

 # backend 
  cd backend
  same commands of frontend

  # flow
  docker file -> img -> container

  # steps
  1) create a Dockerfile
  2) FROM - Python:3.11.slim(base img)
  3) WORKDIR  /app
  4) Copy requirements.txt .
  5) Run - pip install -r requirements.txt
  6) copy . .(SRC,DESTINATION)
  7) EXPOSE 8000
  8) CMD ["uvcorn", "app:app","--host","
  0.0.0.0."] 

#   container contains -
                        source code
                        dependencies
                        packages

 #  inside docker we need only 3 commands
   docker run
   docker build 
   docker pull     

# 

 