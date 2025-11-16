# IKEA AR Backend

This is the backend server for the IKEA AR Furniture application. It provides APIs for furniture management, AR processing, and real-time furniture placement.

## Features

- Real-time plane detection and depth estimation
- Furniture placement validation with physics constraints
- REST API endpoints for furniture management
- Efficient 3D model handling and rendering
- Comprehensive ML model training pipeline

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── endpoints/
│   │   │   └── furniture.py
│   │   └── api.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   ├── ar/
│   │   │   ├── config.py
│   │   │   ├── dataset.py
│   │   │   ├── inference.py
│   │   │   ├── losses.py
│   │   │   ├── model.py
│   │   │   ├── placement_validator.py
│   │   │   └── trainer.py
│   │   └── furniture.py
│   ├── services/
│   │   ├── data_collector.py
│   │   └── data_preprocessor.py
│   └── tests/
│       └── test_ar_models.py
├── data/
│   ├── processed/
│   └── raw/
├── static/
│   ├── images/
│   └── models/
├── inference.py
├── requirements.txt
├── run_tests.py
└── train.py
```

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   .\venv\Scripts\activate  # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Training Models

1. Prepare your dataset in the required format under `data/raw/`.

2. Train the models:
   ```bash
   python train.py --data_dir data/raw --batch_size 32 --num_epochs 100
   ```

## Running Inference

For real-time inference using webcam:
```bash
python inference.py --weights_dir static/models/weights --camera_id 0
```

For processing a single image:
```bash
python inference.py --weights_dir static/models/weights --image path/to/image.jpg --output_dir output
```

## Running Tests

Run all tests:
```bash
python run_tests.py
```

## API Documentation

### Furniture Endpoints

#### GET /api/furniture/
- List all available furniture items

#### GET /api/furniture/{furniture_id}
- Get details of a specific furniture item

#### POST /api/furniture/
- Create a new furniture item

#### POST /api/process-placement/
- Process image for AR furniture placement
- Parameters:
  - image: Image file
  - furniture_id: ID of furniture to place
  - room_width: Optional room width
  - room_height: Optional room height

#### GET /api/furniture/{furniture_id}/model
- Get 3D model data for a furniture item

## Model Architecture

### Plane Detection Model
- ResNet50 backbone
- Feature Pyramid Network
- Binary segmentation output

### Depth Estimation Model
- EfficientNet-B4 encoder
- U-Net style decoder
- Continuous depth map output

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a new Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.