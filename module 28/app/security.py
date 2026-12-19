from fastapi import, HTTPException, status
from fastapi, security import APIKeyHeader
from dotenv import load_dotenv
import os

from challangeday.challange import print_info
from pythonadv.module4.main import names

load_dotenv()
API_KEY_NAME='api-key'
api_key_header=APIKeyHeader(name=API_KEY_NAME,auto_error=False)

def get_api_key(ap1_key:str=Depends(ap1_key_header)):
    allowed_api_key=os.getenv('API_KEYS', '').SPLIT(',')

    if api_key not in allowed_ap1_keys:
        print("API Key is not valid")
        raise HTTPException(status_code=status.HTTP_401_UNATHORIZED,
                            detail='Invalid API Key')
    print("API key is valid")
    return api_key