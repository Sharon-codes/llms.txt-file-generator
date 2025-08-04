from flask import Flask, request, jsonify, send_file, Response
from flask_cors import CORS
from scraper import scrape_website
from seo import generate_structured_llms_text
from utils import send_email_with_attachment
import os
import json

app = Flask(__name__)
CORS(app)

@app.route('/scrape', methods=['POST'])
def scrape():
    """
    Endpoint to handle the scraping request.
    It streams progress to the frontend and then generates the structured file.
    """
    # Get data from JSON request body
    data = request.get_json()
    url = data.get('url')
    email = data.get('email')

    if not url or not email:
        return jsonify({'error': 'URL and email are required'}), 400

    def generate_stream():
        try:
            # The scraper is a generator that yields progress and final data
            scraped_data = []
            
            for result in scrape_website(url):
                if result['type'] == 'progress':
                    yield f"data: {json.dumps({'progress': result['value']})}\n\n"
                elif result['type'] == 'data':
                    scraped_data = result['value']
            
            # Check if we got valid data
            if not scraped_data:
                yield f"data: {json.dumps({'error': 'No content could be scraped from the website.'})}\n\n"
                return

            # Generate the structured SEO text after all scraping is complete
            print("Generating structured text...")
            seo_text = generate_structured_llms_text(scraped_data, url)

            # Save the text to a file
            file_path = "llms.txt"
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(seo_text)
            print(f"File '{file_path}' saved successfully.")

            # Send the email with the generated file
            print(f"Sending email to {email}...")
            email_sent = send_email_with_attachment(email, file_path)
            
            if not email_sent:
                 yield f"data: {json.dumps({'error': 'Scraping complete, but failed to send email.'})}\n\n"
            else:
                 yield f"data: {json.dumps({'message': 'Sifting complete! Check your email for the llms.txt file.', 'progress': 100})}\n\n"
                 print("Process completed successfully.")

        except Exception as e:
            print(f"An error occurred in the stream: {e}")
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    # Use Flask's Response object to stream the content
    return Response(generate_stream(), mimetype='text/event-stream')

@app.route('/download')
def download_file():
    """
    Endpoint to allow downloading the generated llms.txt file.
    """
    return send_file('llms.txt', as_attachment=True, download_name='llms.txt')

if __name__ == '__main__':
    # Using threaded=True allows Flask to handle multiple concurrent requests
    app.run(debug=True, threaded=True)