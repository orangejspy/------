import requests
import urllib3
import warnings

warnings.filterwarnings('ignore')
urllib3.util.ssl_.DEFAULT_CIPHERS = 'ALL:@SECLEVEL=1'

def main():
    res = requests.get(url='http://api.ipipgo.com/ip?cty=US&c=1&pt=1&ft=txt&pat=\n&rep=1&key=f5e48651',  verify=False).text
    print(res)

if __name__ == '__main__':
    main()