import argparse
def caesar(text,shift,decrypt=False):
	"""
	Encrypts or decrypts a message using Casar Cipher.
	"""
	result = ""
	shift = shift%26
	if decrypt:
		shift = -shift

	for char in text:
		if 'A' <= char <= 'Z' or 'a' <= char <= 'z':
			result += chr(ord(char)  + shift)
		else:
			result+=char
	return result

def main():
	"""
	Parses arguments and performs caesar.
	"""
	parser = argparse.ArgumentParser(description="A command line caesar cipher tool.")
	parser.add_argument("message",type=str,help="The message to encode or decode.")
	parser.add_argument("shift",type=int,help="The numeric key to shift the alphabet.")

	group = parser.add_mutually_exclusive_group()
	group.add_argument('-e','--encrypt',action="store_true",help="Encrypt the message.	(default)")
	group.add_argument('-d','--decrypt',action="store_true",help="Decrypt the message.")

	args=parser.parse_args()

	if args.decrypt:
		final_message = caesar(args.message,args.shift,decrypt=True)
		print(f'Decrypted message = {final_message}')
	else:
		final_message = caesar(args.message,args.shift)
		print(f'Encrypted message = {final_message}')

if __name__ == "__main__":
	main()
