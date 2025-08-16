import os
import json
import re

def send_email(event, context):
    try:
        if event.get('body'):
            body = json.loads(event['body'])
        else:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Request body missing'})
            }
        

        receiver_email = body.get('receiver_email')
        subject = body.get('subject')
        body_text = body.get('body_text')
        
        if not all([receiver_email, subject, body_text]):
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'receiver_email, subject, aur body_text sab required hai'})
            }
        

        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, receiver_email):
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Invalid email format'})
            }


        if os.environ.get("IS_OFFLINE"):  
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'message': 'email successfully sent!',
                    'messageId': 'offline-message-123'
                })
            }


    except json.JSONDecodeError:
        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'Invalid JSON format'})
        }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': f'Internal server error: {str(e)}'})
        }