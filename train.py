import torch
from torch.utils.data import DataLoader
import argparse
from pathlib import Path

from app.models.ar.config import ModelConfig
from app.models.ar.dataset import ARDataset, get_data_transforms
from app.models.ar.trainer import Trainer
cd frontend
npm install
npm run dev
def main():
    parser = argparse.ArgumentParser(description='Train AR models')
    parser.add_argument('--data_dir', type=str, required=True, help='Path to dataset directory')
    parser.add_argument('--batch_size', type=int, default=ModelConfig.BATCH_SIZE, help='Batch size')
    parser.add_argument('--num_epochs', type=int, default=ModelConfig.NUM_EPOCHS, help='Number of epochs')
    parser.add_argument('--learning_rate', type=float, default=ModelConfig.LEARNING_RATE, help='Learning rate')
    args = parser.parse_args()
    
    # Update config with command line arguments
    config = ModelConfig()
    config.BATCH_SIZE = args.batch_size
    config.NUM_EPOCHS = args.num_epochs
    config.LEARNING_RATE = args.learning_rate
    
    # Set device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    
    # Get data transforms
    transforms = get_data_transforms(config)
    
    # Create datasets
    train_dataset = ARDataset(
        data_dir=args.data_dir,
        transform=transforms['train'],
        mode='train'
    )
    
    val_dataset = ARDataset(
        data_dir=args.data_dir,
        transform=transforms['val'],
        mode='val'
    )
    
    # Create data loaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=config.BATCH_SIZE,
        shuffle=True,
        num_workers=4,
        pin_memory=True
    )
    
    val_loader = DataLoader(
        val_dataset,
        batch_size=config.BATCH_SIZE,
        shuffle=False,
        num_workers=4,
        pin_memory=True
    )
    
    # Initialize trainer
    trainer = Trainer(config, device)
    
    # Start training
    trainer.train(train_loader, val_loader)

if __name__ == '__main__':
    main()