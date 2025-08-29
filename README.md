# Print Server

A Python Flask server that accepts POST requests and prints the received data using a thermal printer (XP-80C).

## Features

- Accepts POST requests with JSON or plain text data
- Prints content to thermal printer using win32print
- Health check endpoint
- Error handling and response feedback

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure your thermal printer (XP-80C) is connected and configured in Windows.

## Usage

### Start the Server

```bash
python print_server.py
```

The server will start on `http://localhost:5000`

### API Endpoints

#### POST /print
Sends content to the printer.

**JSON Request:**
```bash
curl -X POST http://localhost:5000/print \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello World!\nThis is a test receipt."}'
```

**Plain Text Request:**
```bash
curl -X POST http://localhost:5000/print \
  -H "Content-Type: text/plain" \
  -d "Hello World!\nThis is a test receipt."
```

**Response:**
```json
{
  "success": true,
  "message": "Print successful",
  "printed_content": "Hello World!\nThis is a test receipt."
}
```

#### GET /health
Health check endpoint.

```bash
curl http://localhost:5000/health
```

**Response:**
```json
{
  "status": "healthy",
  "message": "Print server is running"
}
```

### Testing

Run the test script to verify the server is working:

```bash
python test_server.py
```

#### Quick Test with curl

**Simple JSON POST request:**
```bash
curl -X POST http://localhost:5000/print -H "Content-Type: application/json" -d "{\"text\": \"Hello World!\"}"
```

**Simple plain text POST request:**
```bash
curl -X POST http://localhost:5000/print -H "Content-Type: text/plain" -d "Hello World!"
```

**Health check:**
```bash
curl http://localhost:5000/health
```

## Configuration

- **Printer Name**: Currently set to "XP-80C". Update the `printer_name` variable in `print_server.py` if your printer has a different name.
- **Port**: Default port is 5000. Change in the `app.run()` call if needed.

## Error Handling

The server includes comprehensive error handling:
- Invalid requests return 400 status
- Server errors return 500 status
- Print failures are reported in the response

## Dependencies

- Flask: Web framework
- pywin32: Windows API access for printing
- requests: For testing (optional)
