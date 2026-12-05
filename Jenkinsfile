pipeline {
  agent any
  stages {
    stage('Build') {
      steps { sh 'python3 -m py_compile app.py' }
    }
    stage('Test') {
      steps { sh 'python3 -m unittest discover -v' }
    }
    stage('Analyze') {
      steps {
        sh '''
          python3 -m py_compile app.py test_app.py
          if grep -nEi "(password|secret|token)[[:space:]]*=" app.py; then
            echo "Posible secreto en el codigo"; exit 1
          fi
          echo "Analisis estatico basico OK"
        '''
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          mkdir -p despliegue
          cp app.py despliegue/
          python3 -m py_compile despliegue/app.py
          echo "Deploy simulado completado"
        '''
      }
    }
  }
  post {
    success { echo 'PIPELINE COMPLETADO CORRECTAMENTE' }
    failure { echo 'ALERTA: ERROR EN LA EJECUCION DEL PIPELINE' }
  }
}
