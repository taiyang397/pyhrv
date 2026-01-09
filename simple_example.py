#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Simple example script for using pyHRV with basic functionality
"""

import numpy as np
import sys
import os

# Add the pyhrv directory to the path so we can import it directly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'pyhrv'))

# Import basic modules that don't require all dependencies
try:
    # Load sample NNI data using the utility function
    from pyhrv import utils
    
    print("Loading sample NNI data...")
    nni_data = utils.load_sample_nni("long")
    print(f"Loaded NNI data with {len(nni_data)} samples")
    print(f"Sample values: {nni_data[:10]}")
    
    # Calculate basic time domain parameters
    from pyhrv import time_domain
    
    print("\n--- Time Domain Analysis ---")
    try:
        # Calculate basic statistics
        results = time_domain.nni_parameters(nni=nni_data)
        print("NNI Parameters calculated successfully:")
        for key, value in results.items():
            if isinstance(value, float):
                print(f"  {key}: {value:.4f}")
            else:
                print(f"  {key}: {value}")
    except Exception as e:
        print(f"Time domain analysis failed: {e}")
    
    # Calculate SDNN
    try:
        sdnn_result = time_domain.sdnn(nni=nni_data)
        print(f"\nSDNN: {sdnn_result['sdnn']:.4f} ms")
    except Exception as e:
        print(f"SDNN calculation failed: {e}")
    
    # Calculate RMSSD
    try:
        rmssd_result = time_domain.rmssd(nni=nni_data)
        print(f"RMSSD: {rmssd_result['rmssd']:.4f} ms")
    except Exception as e:
        print(f"RMSSD calculation failed: {e}")
    
    # Show basic heart rate calculations
    from pyhrv import tools
    try:
        hr = tools.heart_rate(nni=nni_data)
        print(f"\nAverage Heart Rate: {np.mean(hr):.2f} bpm")
        print(f"Heart Rate Range: {np.min(hr):.2f} - {np.max(hr):.2f} bpm")
    except Exception as e:
        print(f"Heart rate calculation failed: {e}")
        
    print("\nBasic pyHRV functionality demonstrated successfully!")
    
except ImportError as e:
    print(f"Failed to import pyHRV modules: {e}")
    print("\nTrying to manually load sample NNI data...")
    
    # Try to load sample data directly from the file
    try:
        sample_file = os.path.join(os.path.dirname(__file__), 'pyhrv', 'files', 'SampleECG.txt')
        if os.path.exists(sample_file):
            print(f"Found sample file: {sample_file}")
            # Just read a few lines to show the file exists
            with open(sample_file, 'r') as f:
                lines = f.readlines()[:10]  # First 10 lines
                print("Sample data (first 10 lines):")
                for i, line in enumerate(lines):
                    print(f"{i+1:2d}: {line.strip()}")
        else:
            print(f"Sample file not found: {sample_file}")
            
        # Create synthetic NNI data for demonstration
        print("\nCreating synthetic NNI data for demonstration...")
        nni_synthetic = np.random.normal(loc=800, scale=50, size=1000)  # 1000 NNI intervals in ms
        nni_synthetic = np.abs(nni_synthetic)  # Ensure positive values
        
        print(f"Synthetic NNI data created with {len(nni_synthetic)} samples")
        print(f"Mean NNI: {np.mean(nni_synthetic):.2f} ms")
        print(f"Std NNI: {np.std(nni_synthetic):.2f} ms")
        
    except Exception as e:
        print(f"Error creating synthetic data: {e}")

except Exception as e:
    print(f"Unexpected error: {e}")

print("\nScript completed.")