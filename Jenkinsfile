pipeline {
    agent any

    // options {
    //     skipDefaultCheckout(true)
    //     timestamps()
    //     timeout(time: 20, unit: 'MINUTES')
    //     buildDiscarder(logRotator(numToKeepStr: '10'))
    // }

    environment {
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
        PYTHONDONTWRITEBYTECODE = '1'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    which python3
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python3 -m pip install --upgrade pip
                    .venv/bin/python3 -m pip install -r requirements.txt
                    .venv/bin/python3 -m playwright install --with-deps chromium
                '''
            }
        }

        stage('Run tests') {
            steps {
                sh '''
                    mkdir -p reports
                    .venv/bin/python3 -m pytest -v \\
                        --html=reports/pytest-report.html \\
                        --self-contained-html \\
                        --junitxml=reports/junit.xml
                '''
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/junit.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/**, artifacts/**, test-results/**', allowEmptyArchive: true
            publishHTML(target: [
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: 'reports',
                reportFiles: 'pytest-report.html',
                reportName: 'Playwright Test Report'
            ])
        }
    }
}
