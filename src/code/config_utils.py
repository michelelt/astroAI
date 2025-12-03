import os
import datetime

def create_storage_dir():
    dirname = datetime.datetime.now().isoformat().split('T')[0]
    dirname = os.path.join('data', dirname)
    if not os.path.exists(dirname):
        os.makedirs(dirname)
    if not os.path.exists(os.path.join(dirname, 'images')):
        os.makedirs(os.path.join(dirname, 'images'))
    
    if not os.path.exists(os.path.join(dirname, 'horoscopes')):
        os.makedirs(os.path.join(dirname, 'horoscopes'))

    if not os.path.exists(os.path.join(dirname, 'posts')):
        os.makedirs(os.path.join(dirname, 'posts'))
    return dirname