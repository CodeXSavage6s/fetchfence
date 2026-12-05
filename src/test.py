from fetchfence.redirects import follow_redirects

url = "https://httpbin.org/redirect/3"

result = follow_redirects(url)

print("\n--- FetchFence Redirect Test ---")
print("URL:", url)
print("Allowed:", result["allowed"])
print("Final URL:", result.get("final_url"))
print("Status:", result.get("status_code"))
print("History:", result["history"])
print("Reason:", result.get("reason"))