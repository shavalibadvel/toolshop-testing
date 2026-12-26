pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 20, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    environment {
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
        PYTHONDONTWRITEBYTECODE = '1'
    }

    stages {
        stage('Install dependencies') {
            steps {
                sh '''
                    which python3
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python3 -m pip install --upgrade pip
                    .venv/bin/python3 -m pip install -r requirements.txt
                    .venv/bin/python3 -m pip install allure-pytest
                    .venv/bin/python3 -m playwright install chromium
                '''
            }
        }

        stage('Run tests') {
            steps {
                sh '''
                    mkdir -p reports
                    .venv/bin/python3 -m pytest -v \
                        --html=reports/pytest-report.html \
                        --self-contained-html \
                        --junitxml=reports/junit.xml\
                        --alluredir=reports/allure-results \
                        --clean-alluredir
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
            allure([
            includeProperties: false,
            jdk: '',
            properties: [],
            reportBuildPolicy: 'ALWAYS',
            results: [[path: 'reports/allure-results']]
        ])
            archiveArtifacts artifacts: 'reports/**, artifacts/**, test-results/**', allowEmptyArchive: true
        }
    }
}
