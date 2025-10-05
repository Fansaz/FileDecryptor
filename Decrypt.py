import subprocess
import sys

ENC_FILE = "Encrypted_file_name"
OUT_FILE = "Desired_output_name"
Magic = b"hex_key_format"

def try_key(hexkey: str) -> bool:
	"""Try decrypting with a given hex key, return True if it looks like the desired format"""
	r = subprocess.run(
		["openssl", "enc", "-d", "-aes-128-ecb",
		 "-in", ENC_FILE,
	 	 "-out", "/dev/stdout",
		 "-K", hexkey],
		capture_output=True
	)
	return(r.returncode == 0) and r.stdout.startswith(MAGIC)

def save_with_key(hexkey: str):
	"""Decrypt and save final file with correct key."""
	subprocess.run(
		["openssl", "enc", "-d", "-aes-128-ecb",
		 "-in", ENC_FILE,
		 "-out", OUT_FILE,
		 "-K", hexkey],
		check=True,
		stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
	)

def main():
	print("[*] Starting brute force AES-128-ECB...")
	try:
		for key inrange(0xFFFFF):
			hexkey = format(key, "x")# natural hex: 1,2,...9,a,b,c,...
			print("Trying key : "+ hexkey)
			if try_key(hexkey):
				print(f"[+] Key found: {hexkey}")
				save_with_key(hexkey)
				print(f"[+] Decrypted file saved as {OUT_FILE}")
				return
		print("[-] Key not found up to 0x1235.")
	except KeyboardInterrupt:
			print("\n[!] Interrupted by user.")
			sys.exit(130)
			
if __name__ == "__main__":
	main()
			
