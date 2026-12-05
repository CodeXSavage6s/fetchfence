from .redirects import follow_redirects


def core(url):
    return follow_redirects(url)


#print(core("https://httpbin.org/redirect/3"))