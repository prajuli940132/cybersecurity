import tldextract
import Levenshtein as lv

legitimate_domain_name=["exampl.com","facebook.com","google.com"]

test_urls=[
    "http://example.com",
    "http://google.com",
    "http://facebook.com",
    "http://rnicrosoft.com",
    "http://facebook.com/login"
]
def extract_domain_parts(url):
    extracted=tldextract.extract(url)
    return extracted.subdomain,extracted.domain,extracted.suffix

def is_misspelled_domain(domain,legitimate_domain_name,threshold=0.9):
    for(legitimate_domain) in legitimate_domain_name:
        similarity=lv.ratio(domain,legitimate_domain)
        if similarity>=threshold:
            return False #it is a legitimate domain 
    return True
def is_phishing_url(url,legitimate_domain_name):
    subdomain, domain, suffix=extract_domain_parts(url)

    #check if it is a known legitimate domain
    if f"{domain}.{suffix}" in legitimate_domain_name:
        return False
    
    #check for misspelled domain name
    if is_misspelled_domain(domain,legitimate_domain_name):
        print(f"potential phishing detected: {url}")
        return True
    return False

if __name__=="__main__":
    for url in test_urls:
        is_phishing_url(url,legitimate_domain_name)