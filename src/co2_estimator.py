"""
CO2 Emissions Estimation Module

Estimates CO2 emissions based on model parameters and training specifications.
Based on research from Strubell et al. (2019) and Patterson et al. (2021).
"""

from typing import Optional


class CO2Estimator:
    """Estimate CO2 emissions for AI models"""
    
    # Hardware power consumption (watts)
    HARDWARE_POWER = {
        'V100': 300,
        'A100': 400,
        'T4': 70,
        'TPU': 250,
        'Unknown': 200,
    }
    
    # Global average electricity CO2 intensity (kg CO2/kWh)
    # Varies by region: US ~0.45, EU ~0.3, China ~0.6
    DEFAULT_CO2_INTENSITY = 0.475
    
    @staticmethod
    def estimate_co2_from_parameters(
        num_parameters: float,
        training_hours: Optional[float] = None,
        hardware: str = 'V100',
        co2_intensity: float = DEFAULT_CO2_INTENSITY
    ) -> float:
        """
        Estimate CO2 emissions based on model size and training specs.
        
        Based on research from:
        - Strubell et al. (2019): Energy and Policy Considerations for Deep Learning in NLP
        - Patterson et al. (2021): Carbon Emissions and Large Neural Network Training
        
        Args:
            num_parameters: Number of model parameters (in millions)
            training_hours: Estimated training time (hours). 
                           If None, estimated from params (~1 hour per 10M parameters)
            hardware: GPU type used for training (V100, A100, T4, TPU, Unknown)
            co2_intensity: Electricity CO2 intensity (kg CO2/kWh). 
                          Default is global average (0.475)
        
        Returns:
            Estimated CO2 in kg (rounded to 2 decimals)
            
        Example:
            >>> estimator = CO2Estimator()
            >>> co2 = estimator.estimate_co2_from_parameters(110)  # BERT-base
            >>> print(f"{co2} kg CO2")
            1567.5 kg CO2
        """
        
        # If training hours not provided, estimate from model size
        if training_hours is None:
            # Heuristic: ~1 hour per 10M parameters for base training
            training_hours = num_parameters / 10
        
        # Get hardware power consumption
        power_w = CO2Estimator.HARDWARE_POWER.get(hardware, 200)
        
        # Convert to kWh
        power_kwh = (power_w / 1000) * training_hours
        
        # Calculate CO2
        estimated_co2 = power_kwh * co2_intensity
        
        return round(estimated_co2, 2)
    
    @staticmethod
    def parse_parameter_string(param_str: str) -> Optional[float]:
        """
        Parse parameter strings like '110M', '1.5B', '7B' to millions.
        
        Args:
            param_str: String representation of parameters
                      Examples: '110M', '1.5B', '7B', '1000'
        
        Returns:
            Number of parameters in millions, or None if invalid
            
        Example:
            >>> CO2Estimator.parse_parameter_string('110M')
            110.0
            >>> CO2Estimator.parse_parameter_string('1.5B')
            1500.0
            >>> CO2Estimator.parse_parameter_string('7B')
            7000.0
        """
        if not param_str:
            return None
        
        param_str = str(param_str).upper().strip()
        param_str = param_str.replace(',', '')
        
        try:
            if 'B' in param_str:  # Billions
                return float(param_str.replace('B', '')) * 1000
            elif 'M' in param_str:  # Millions
                return float(param_str.replace('M', ''))
            elif 'K' in param_str:  # Thousands
                return float(param_str.replace('K', '')) / 1000
            else:
                # Assume it's a raw number
                num = float(param_str)
                # If it's a huge number, assume it's actual parameter count
                if num > 1000000:
                    return num / 1000000
                return num
        except (ValueError, TypeError):
            return None
    
    @staticmethod
    def get_regional_co2_intensity(region: str) -> float:
        """
        Get CO2 intensity for a specific region.
        
        Args:
            region: Country or region name
            
        Returns:
            CO2 intensity in kg CO2/kWh
        """
        regional_intensity = {
            'France': 0.075,
            'Denmark': 0.120,
            'US': 0.380,
            'Germany': 0.350,
            'China': 0.600,
            'India': 0.650,
            'UK': 0.300,
            'Japan': 0.450,
            'Brazil': 0.080,
            'World': 0.475,  # Global average
        }
        
        return regional_intensity.get(region, CO2Estimator.DEFAULT_CO2_INTENSITY)


def main():
    """Example usage of CO2Estimator"""
    estimator = CO2Estimator()
    
    # Example 1: BERT-base
    print("Example 1: BERT-base (110M parameters)")
    co2_bert = estimator.estimate_co2_from_parameters(110)
    print(f"  Estimated CO2: {co2_bert} kg\n")
    
    # Example 2: GPT-2
    print("Example 2: GPT-2 (1.5B parameters)")
    co2_gpt2 = estimator.estimate_co2_from_parameters(1500)
    print(f"  Estimated CO2: {co2_gpt2} kg\n")
    
    # Example 3: With regional intensity
    print("Example 3: BERT-base trained in France (low-carbon grid)")
    co2_france = estimator.estimate_co2_from_parameters(
        110,
        co2_intensity=estimator.get_regional_co2_intensity('France')
    )
    print(f"  Estimated CO2: {co2_france} kg\n")
    
    # Example 4: Parse parameters
    print("Example 4: Parameter parsing")
    params = ['110M', '1.5B', '7B', '350']
    for p in params:
        parsed = estimator.parse_parameter_string(p)
        print(f"  {p:>5} → {parsed:>7} million parameters")


if __name__ == "__main__":
    main()
