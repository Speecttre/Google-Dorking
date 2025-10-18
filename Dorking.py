import requests
from colorama import Fore, Back, Style
import argparse
import sys

# HTTP status codes
ok = [200, 201, 204, 301, 302]
error = [400, 401, 403, 404, 500, 503, 502, 501]

# Argument parser setup
parser = argparse.ArgumentParser(description="Check HTTP status codes for given domain and dorks.")
parser.add_argument('-d', '--domain', help='Domain to search', required=True)
parser.add_argument('-o', '--output', help='Output file', required=True)
args = parser.parse_args()

domain = args.domain
saved_results = []
urls = []


def check_status_code(domain, dork):
    try:
        # Creating the full URL
        full_url = f"https://{domain}/{dork.strip()}"
        response = requests.get(full_url)
        urls.append(full_url)

        # Output based on the status code
        if response.status_code in ok:
            print(Fore.GREEN + f" site:{domain} {dork.strip()} [{response.status_code}] - OK")
        elif response.status_code in error:
            print(Fore.RED + f"site:{domain} {dork.strip()} [{response.status_code}] - Error")
        else:
            print(f"site:{domain} {dork.strip()} - Error: {response.status_code}")

        # Save the results
        saved_results.append({'url': full_url, 'status_code': response.status_code})
    except requests.exceptions.RequestException as e:
        print(f"Error with site:{domain} {dork.strip()}: {e}")


def main():
    try:
        # Opening the dork_list.txt file
        with open("all-google-dorks.txt", "r", encoding='utf-8') as file:
            # Reading and processing each line of the file
            for dork in file:
                dork = dork.strip()  # Removing extra spaces from each line
                # Checking the URL for each domain and dork
                check_status_code(domain, dork)  # Check the domain and dork

        # Writing the results to the output file
        output_file = args.output
        with open(output_file, 'a') as file:
            for result in saved_results:
                file.write(f"URL: {result['url']} - Status Code: {result['status_code']}\n")

    except KeyboardInterrupt:
        # If the process is interrupted by Ctrl+C, exit gracefully
        print("\nProcess interrupted by user. Exiting gracefully.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


