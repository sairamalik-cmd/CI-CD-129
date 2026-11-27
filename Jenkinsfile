pipeline {
  agent any
  environment {
    IMAGE = 'cicd-site'
    NET   = 'lab11-net'
  }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Package') {
      steps {
        sh '''
          docker build -t ${IMAGE}:${BUILD_NUMBER} -t ${IMAGE}:latest .
          docker build -t cicd-test-agent -f tests/Dockerfile tests
        '''
      }
    }
    stage('Start Staging') {
      steps {
        sh '''
          docker network create ${NET} || true
          docker rm -f cicd-staging || true
          docker run -d --name cicd-staging --network ${NET} ${IMAGE}:${BUILD_NUMBER}
          sleep 3
        '''
      }
    }
    stage('Test') {
      agent {
        docker {
          image 'cicd-test-agent'
          args '--network lab11-net --shm-size=1g -e HOME=/tmp'
          reuseNode true
        }
      }
      environment { BASE_URL = 'http://cicd-staging' }
      steps {
        sh 'pytest -v --junitxml=results.xml tests'
      }
      post {
        always {
          junit 'results.xml'
          archiveArtifacts artifacts: 'screenshot.png', allowEmptyArchive: true
        }
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          docker rm -f cicd-prod || true
          docker run -d --name cicd-prod -p 8081:80 --restart unless-stopped ${IMAGE}:${BUILD_NUMBER}
        '''
      }
    }
  }
  post {
    always { sh 'docker rm -f cicd-staging || true' }
  }
}
