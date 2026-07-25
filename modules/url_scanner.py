from urllib.parse import urlparse
import ipaddress


def analyse_url(url):

    parsed_url = urlparse(url)

    risk_score = 0
    findings = []

    if parsed_url.scheme != "https":
        findings.append("HTTP is used instead of HTTPS.")
        risk_score += 1

    if len(url) > 75:
        findings.append("URL is unusually long.")
        risk_score += 1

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

    for word in keywords:
        if word.lower() in url.lower():
            findings.append(f"Suspicious keyword detected: {word}")
            risk_score += 1
    domain = parsed_url.netloc

    try:
        ipaddress.ip_address(domain)
        findings.append("URL uses an IP address.")
        risk_score += 2
    except ValueError:
        pass
    parts = domain.split(".")

    if len(parts) > 3:
        findings.append("Too many subdomains detected.")
        risk_score += 1
    if risk_score <= 1:
        verdict = "LOW"
    elif risk_score <= 3:
        verdict = "MEDIUM"
    else:
        verdict = "HIGH"

    return {
        "risk_score": risk_score,
        "verdict": verdict,
        "findings": findings
    }


if __name__ == "__main__":

    url = input("Enter URL: ")

    result = analyse_url(url)

    print("\nRisk Score:", result["risk_score"])
    print("Verdict:", result["verdict"])

    if result["findings"]:
        print("\nFindings:")
        for item in result["findings"]:
            print("-", item)
    else:
        print("\nNo suspicious indicators detected.")