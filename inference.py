import cv2
import argparse
from pathlib import Path
import time
import numpy as np

from app.models.ar.inference import ARInferenceEngine
from app.models.ar.config import ModelConfig

def main():
    parser = argparse.ArgumentParser(description='Run AR inference')
    parser.add_argument('--weights_dir', type=str, required=True, help='Path to model weights directory')
    parser.add_argument('--camera_id', type=int, default=0, help='Camera device ID')
    parser.add_argument('--furniture_model', type=str, help='Path to furniture 3D model')
    args = parser.parse_args()
    
    # Initialize inference engine
    config = ModelConfig()
    engine = ARInferenceEngine(config, args.weights_dir)
    
    # Open camera
    cap = cv2.VideoCapture(args.camera_id)
    
    # Load furniture model if provided
    furniture_model = None
    if args.furniture_model:
        # TODO: Implement 3D model loading
        pass
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Process frame
            start_time = time.time()
            results = engine.process_frame(frame)
            fps = 1.0 / (time.time() - start_time)
            
            # Visualize results
            viz_frame = visualize_results(frame, results, fps)
            
            # Display
            cv2.imshow('AR View', viz_frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1)
            if key == 27:  # ESC
                break
            
    finally:
        cap.release()
        cv2.destroyAllWindows()

def visualize_results(frame: np.ndarray, results: dict, fps: float) -> np.ndarray:
    """Visualize inference results"""
    viz_frame = frame.copy()
    
    # Draw plane mask overlay
    plane_mask = results['plane_mask']
    viz_frame[plane_mask > 0] = viz_frame[plane_mask > 0] * 0.7 + np.array([0, 255, 0], dtype=np.uint8) * 0.3
    
    # Draw placement points
    for point in results['placement_points']:
        x, y = int(point[0]), int(point[1])
        cv2.circle(viz_frame, (x, y), 5, (0, 0, 255), -1)
    
    # Draw FPS
    cv2.putText(viz_frame, f"FPS: {fps:.1f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    return viz_frame

if __name__ == '__main__':
    main()