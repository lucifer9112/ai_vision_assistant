from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from ..camera.multi_camera import MultiCameraManager
from ..alerting.alert_manager import alert_manager
from ..vision.scene_memory import memory
import json

app = FastAPI(title="AI Vision Assistant Dashboard")

# Mount static files (would need to create static/ directory)
# app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """Main dashboard page"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AI Vision Assistant Dashboard</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            .camera-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; }
            .camera-card { border: 1px solid #ccc; padding: 10px; border-radius: 5px; }
            .alert-list { margin-top: 20px; }
            .alert { background: #ffebee; padding: 10px; margin: 5px 0; border-radius: 3px; }
        </style>
    </head>
    <body>
        <h1>AI Vision Assistant Dashboard</h1>
        
        <h2>Camera Status</h2>
        <div id="camera-status" class="camera-grid">
            <!-- Camera status will be loaded here -->
        </div>
        
        <h2>Recent Alerts</h2>
        <div id="alerts" class="alert-list">
            <!-- Alerts will be loaded here -->
        </div>
        
        <h2>Scene Memory</h2>
        <div id="memory">
            <!-- Memory data will be loaded here -->
        </div>
        
        <script>
            async function updateDashboard() {
                // Fetch camera status
                const cameraResponse = await fetch('/api/camera-status');
                const cameraData = await cameraResponse.json();
                
                // Fetch alerts
                const alertResponse = await fetch('/api/alerts');
                const alertData = await alertResponse.json();
                
                // Fetch memory
                const memoryResponse = await fetch('/api/memory');
                const memoryData = await memoryResponse.json();
                
                // Update UI
                updateCameraStatus(cameraData);
                updateAlerts(alertData);
                updateMemory(memoryData);
            }
            
            function updateCameraStatus(data) {
                const container = document.getElementById('camera-status');
                container.innerHTML = '';
                
                for (const [camId, status] of Object.entries(data)) {
                    const card = document.createElement('div');
                    card.className = 'camera-card';
                    card.innerHTML = `
                        <h3>Camera ${camId}</h3>
                        <p>Status: ${status.active ? 'Active' : 'Inactive'}</p>
                        <p>Frames: ${status.frame_count}</p>
                        <p>Last Result: ${status.last_result.substring(0, 100)}...</p>
                    `;
                    container.appendChild(card);
                }
            }
            
            function updateAlerts(alerts) {
                const container = document.getElementById('alerts');
                container.innerHTML = '';
                
                alerts.forEach(alert => {
                    const alertDiv = document.createElement('div');
                    alertDiv.className = 'alert';
                    alertDiv.innerHTML = `
                        <strong>${alert.type.toUpperCase()}</strong>: ${alert.message || alert.subject}
                        <br><small>${new Date(alert.timestamp * 1000).toLocaleString()}</small>
                    `;
                    container.appendChild(alertDiv);
                });
            }
            
            function updateMemory(memoryData) {
                const container = document.getElementById('memory');
                container.innerHTML = `<pre>${JSON.stringify(memoryData.slice(-5), null, 2)}</pre>`;
            }
            
            // Update every 5 seconds
            setInterval(updateDashboard, 5000);
            updateDashboard(); // Initial load
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/api/camera-status")
async def get_camera_status():
    """API endpoint for camera status"""
    # In a real implementation, this would access the global camera manager
    return {"cam1": {"active": True, "frame_count": 1000, "last_result": "Sample analysis"}}

@app.get("/api/alerts")
async def get_alerts():
    """API endpoint for alerts"""
    return alert_manager.get_alert_history()

@app.get("/api/memory")
async def get_memory():
    """API endpoint for scene memory"""
    return memory[-10:] if memory else []

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)