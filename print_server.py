from flask import Flask, request, jsonify
import win32print
import json

app = Flask(__name__)

def print_receipt(text_content):
    """Print receipt using win32print library"""
    try:
        printer_name = "XP-80C"  # Make sure it's exactly as shown in your settings
        
        hPrinter = win32print.OpenPrinter(printer_name)
        hJob = win32print.StartDocPrinter(hPrinter, 1, ("Receipt", None, "RAW"))
        win32print.StartPagePrinter(hPrinter)

        # Convert text to bytes and prepare for printing
        text_bytes = text_content.encode('utf-8')
        
        # ESC @ = init, \n = line feed, \x1D\x56\x00 = full cut
        raw_data = (
            b'\x1B\x40'                        # Initialize
            + text_bytes                       # Your receipt text
            + b'\n\n\n\n\n'                    # Feed paper (important before cutting)
            + b'\x1D\x56\x00'                  # Full cut
        )
        
        win32print.WritePrinter(hPrinter, raw_data)
        win32print.EndPagePrinter(hPrinter)
        win32print.EndDocPrinter(hPrinter)
        win32print.ClosePrinter(hPrinter)
        
        return True, "Print successful"
    except Exception as e:
        return False, f"Print failed: {str(e)}"

@app.route('/print', methods=['POST'])
def print_endpoint():
    """Endpoint to handle POST requests for printing"""
    try:
        # Get data from request
        if request.is_json:
            data = request.get_json()
            text_content = data.get('text', '')
        else:
            text_content = request.get_data(as_text=True)
        
        if not text_content:
            return jsonify({
                'success': False,
                'message': 'No text content provided'
            }), 400
        
        # Print the content
        success, message = print_receipt(text_content)
        
        return jsonify({
            'success': success,
            'message': message,
            'printed_content': text_content
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Server error: {str(e)}'
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Print server is running'
    })

if __name__ == '__main__':
    print("Starting Print Server...")
    print("Server will be available at: http://localhost:5000")
    print("POST endpoint: http://localhost:5000/print")
    print("Health check: http://localhost:5000/health")
    app.run(host='0.0.0.0', port=5000, debug=True)
