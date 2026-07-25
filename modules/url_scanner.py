from urllib.parse import urlparse
import ipaddress

url = input("Enter URL: ")

parsed_url = urlparse(url)

risk_score = 0

print("\n------------------------------")
print("      URL ANALYSIS REPORT")
print("------------------------------")

print("Protocol :", parsed_url.scheme)
print("Domain   :", parsed_url.netloc)
print("Path     :", parsed_url.path)
print("Query    :", parsed_url.query)

print("\n------------------------------")
print("      SECURITY CHECKS")
print("------------------------------")

if parsed_url.scheme == "https":
    print("✅ HTTPS is used.")
else:
    print("⚠ HTTP is used.")
    risk_score += 1

url_length = len(url)

print("\nURL Length :", url_length)

if url_length > 75:
    print("⚠ URL is unusually long.")
    risk_score += 1
else:
    print("✅ URL length is normal.")

keywords = [
    "login",
    "verify",
    "update",
    "secure",
    "account",
    "bank",
    "password",
    "signin"
]

found = False

for word in keywords:
    if word.lower() in url.lower():

        if not found:
            print("\n⚠ Suspicious Keywords Found:")
            found = True

        print("-", word)
        risk_score += 1

if not found:
    print("\n✅ No suspicious keywords detected.")

domain = parsed_url.netloc

try:
    ipaddress.ip_address(domain)

    print("\n⚠ URL uses an IP address instead of a domain.")
    risk_score += 2

except ValueError:
    print("\n✅ Domain name is used.")

parts = domain.split(".")

print("\nSubdomains :", len(parts) - 2)

if len(parts) > 3:
    print("⚠ Too many subdomains detected.")
    risk_score += 1
else:
    print("✅ Normal number of subdomains.")

print("\n------------------------------")
print("FINAL RESULT")
print("------------------------------")

print("Risk Score :", risk_score)

if risk_score <= 1:
    print("🟢 LOW RISK")

elif risk_score <= 3:
    print("🟡 MEDIUM RISK")

else:
    print("🔴 HIGH RISK")