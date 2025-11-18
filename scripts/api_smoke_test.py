import requests
import time

BASE = 'http://127.0.0.1:8000/api/'

def register(username, password, role='applicant'):
    payload = {
        'username': username,
        'password': password,
        'role': role,
    }
    r = requests.post(BASE + 'register/', json=payload)
    return r

def token(username, password):
    r = requests.post(BASE + 'token/', json={'username': username, 'password': password})
    return r

def create_job(access_token, title='Test Job', description='Desc', salary='1000.00', location='Remote'):
    headers = {'Authorization': f'Bearer {access_token}'}
    payload = {
        'title': title,
        'description': description,
        'salary': salary,
        'location': location,
    }
    r = requests.post(BASE + 'jobs/', json=payload, headers=headers)
    return r

def apply_job(access_token, job_id, resume_link='http://example.com/resume.pdf'):
    headers = {'Authorization': f'Bearer {access_token}'}
    payload = {'job_id': job_id, 'resume_link': resume_link}
    r = requests.post(BASE + 'apply/', json=payload, headers=headers)
    return r


if __name__ == '__main__':
    print('Starting API smoke test against', BASE)

    # Register employer
    print('\nRegistering employer...')
    r = register('employer1', 'Testpass123!', role='employer')
    print('status', r.status_code, r.text)

    time.sleep(0.5)

    # Register applicant
    print('\nRegistering applicant...')
    r = register('applicant1', 'Testpass123!', role='applicant')
    print('status', r.status_code, r.text)

    time.sleep(0.5)

    # Get tokens
    print('\nGetting tokens for employer...')
    r = token('employer1', 'Testpass123!')
    print('status', r.status_code, r.text)
    if r.status_code != 200:
        print('Failed to get employer token, aborting')
        raise SystemExit(1)
    employer_access = r.json()['access']

    print('\nGetting tokens for applicant...')
    r = token('applicant1', 'Testpass123!')
    print('status', r.status_code, r.text)
    if r.status_code != 200:
        print('Failed to get applicant token, aborting')
        raise SystemExit(1)
    applicant_access = r.json()['access']

    time.sleep(0.5)

    # Create a job
    print('\nCreating job as employer...')
    r = create_job(employer_access, title='Backend Developer', description='Do stuff', salary='120000.00', location='NYC')
    print('status', r.status_code, r.text)
    if r.status_code not in (200,201):
        print('Failed to create job, aborting')
        raise SystemExit(1)
    job = r.json()
    job_id = job.get('id')

    time.sleep(0.5)

    # Applicant applies
    print('\nApplicant applying to job...')
    r = apply_job(applicant_access, job_id, resume_link='http://example.com/resume.pdf')
    print('status', r.status_code, r.text)

    print('\nSmoke test finished')
