subject = {}
subject = {
    "subject_id": ...,
    "session": ...,           
    "raw": {
        "max30102": {
            "timestamp": np.array(...), 
            "red": np.array(...),
            "ired": np.array(...),
            "green": np.array(...),
            "fs" : fs,
            "length": np.shape(samples)[0],,
        },
    },
    "reports": {
        "max30102": {
            "metrics": {
                'spo2': {
                "value":np.array(...),
                "timestamp":np.array(...),
                },f        'hr': {
                    "timestamp":np.array(...),
                    "value": (np.arary(...), np.arary(...),np.arary(...))
                },
                'temp': {
                    "timestamps": np.array(...),
                    "value": np.array(...),
                }
            },
            'file': str(...),

        },
        "masimo": {
            'spo2': {
                "value": np.array(...),
                "timestamps": np.array(...),
            },
            'hr': {
                "timestamps": np.array(...),
                "value": np.array(...),
            },
            'respiratoration': {
                "timestamps":...,
                "value": ...,
            },
            'pleth_variability': {
                "timestamps": np.array(...),
                "value": np.array(...),
            },
            'perfusion_index': {
                "timestamps": np.array(...),
                "value": np.array(...),
            },
            'file': str(...),
        },
    },
    "preprocessed": {
        "max30102": {
            "red": np.array(...),
            "ired": np.array(...),
        }
    },
    "processed": {
        "algorithm_1": {
            "red": {...},
            "ired": {...},
            "green": {...},
        },
        "algorithm_2": {...}
    },
    "metadata": {
        "age": 25,
        "sex": "M",
        "skin_color": "light"
    }
}