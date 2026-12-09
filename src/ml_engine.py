"""
Machine Learning engine module for SmartStudentML
Handles CGPA prediction using various regression algorithms
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from typing import Dict, Tuple, Optional, Any
import warnings
import pickle
from pathlib import Path

warnings.filterwarnings('ignore')

import config


class MLEngine:
    """Machine Learning engine for CGPA prediction"""
    
    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()
        self.models = {}
        self.evaluation_results = {}
        self.best_model = None
        self.best_model_name = None
        self.X_train = None
        self.X_test = None
        self.X_train_scaled = None
        self.X_test_scaled = None
        self.y_train = None
        self.y_test = None
        self.label_encoders = {}
        self.scaler = None
        self.feature_columns = None
    
    def prepare_data(self) -> Tuple[bool, str]:
        """
        Prepare data for ML training with feature engineering
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            # Check if target variable exists
            if config.TARGET_VARIABLE not in self.df.columns:
                return False, f"Target variable '{config.TARGET_VARIABLE}' not found in dataset"
            
            # Remove rows with missing target variable
            self.df = self.df[self.df[config.TARGET_VARIABLE].notna()].copy()
            
            if len(self.df) < 10:
                return False, "Insufficient data for training (need at least 10 valid records)"
            
            # Select features
            available_features = [f for f in config.ML_FEATURES if f in self.df.columns]
            
            if len(available_features) == 0:
                return False, "No valid features found for training"
            
            # Create feature matrix
            X = self.df[available_features].copy()
            y = self.df[config.TARGET_VARIABLE].copy()
            
            # Feature engineering: Add derived features for better prediction
            # Average of all assessment scores (current semester performance)
            score_columns = ['Assignment_Score', 'Quiz_Score', 'Assessment_Score', 
                           'Midterm_Score', 'Final_Score']
            available_scores = [col for col in score_columns if col in X.columns]
            if len(available_scores) > 0:
                X['Average_Score'] = X[available_scores].mean(axis=1)
                # Weighted average (giving more weight to major exams)
                if all(col in X.columns for col in ['Midterm_Score', 'Final_Score']):
                    weights = []
                    if 'Assignment_Score' in X.columns:
                        weights.append(0.1)
                    if 'Quiz_Score' in X.columns:
                        weights.append(0.1)
                    if 'Assessment_Score' in X.columns:
                        weights.append(0.15)
                    if 'Midterm_Score' in X.columns:
                        weights.append(0.25)
                    if 'Final_Score' in X.columns:
                        weights.append(0.4)
                    
                    # Normalize weights
                    weight_sum = sum(weights)
                    weights = [w/weight_sum for w in weights]
                    
                    weighted_scores = sum(X[col] * w for col, w in zip(available_scores, weights))
                    X['Weighted_Score'] = weighted_scores
            
            # Performance change indicator (difference from previous CGPA in normalized score)
            if 'Previous_CGPA' in X.columns and 'Average_Score' in X.columns:
                # Convert CGPA to percentage scale (0-4 -> 0-100)
                previous_percentage = (X['Previous_CGPA'] / 4.0) * 100
                X['Performance_Change'] = X['Average_Score'] - previous_percentage
            
            # Attendance-Study interaction (students who study more but attend less)
            if 'Attendance_Percentage' in X.columns and 'Study_Hours_Per_Day' in X.columns:
                X['Attendance_Study_Ratio'] = X['Attendance_Percentage'] / (X['Study_Hours_Per_Day'] + 1)
            
            # Handle missing values in features
            for col in X.columns:
                if X[col].isnull().any():
                    if X[col].dtype in ['float64', 'int64']:
                        X[col].fillna(X[col].median(), inplace=True)
                    else:
                        X[col].fillna(X[col].mode()[0] if not X[col].mode().empty else 'Unknown', inplace=True)
            
            # Encode categorical features
            for cat_feature in config.CATEGORICAL_FEATURES:
                if cat_feature in X.columns:
                    le = LabelEncoder()
                    X[cat_feature] = le.fit_transform(X[cat_feature].astype(str))
                    self.label_encoders[cat_feature] = le
            
            # Store feature columns for later use
            self.feature_columns = X.columns.tolist()
            
            # Split data
            self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
                X, y, test_size=config.TEST_SIZE, random_state=config.RANDOM_SEED
            )
            
            # Standardize features (important for some models)
            self.scaler = StandardScaler()
            self.X_train_scaled = self.scaler.fit_transform(self.X_train)
            self.X_test_scaled = self.scaler.transform(self.X_test)
            
            return True, f"Data prepared successfully: {len(self.X_train)} training samples, {len(self.X_test)} test samples, {len(self.feature_columns)} features"
        
        except Exception as e:
            return False, f"Error preparing data: {str(e)}"
    
    def train_models(self) -> Tuple[bool, str]:
        """
        Train multiple regression models and evaluate them
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            if self.X_train is None or self.y_train is None:
                return False, "Data not prepared. Call prepare_data() first."
            
            # Initialize models with improved hyperparameters
            self.models = {
                'DummyRegressor': DummyRegressor(strategy='mean'),
                'LinearRegression': LinearRegression(),
                'DecisionTreeRegressor': DecisionTreeRegressor(
                    random_state=config.RANDOM_SEED, 
                    max_depth=10,
                    min_samples_split=10,
                    min_samples_leaf=5
                ),
                'RandomForestRegressor': RandomForestRegressor(
                    n_estimators=200, 
                    random_state=config.RANDOM_SEED, 
                    max_depth=15,
                    min_samples_split=10,
                    min_samples_leaf=4,
                    n_jobs=-1
                ),
                'GradientBoostingRegressor': GradientBoostingRegressor(
                    n_estimators=150, 
                    random_state=config.RANDOM_SEED, 
                    max_depth=5,
                    learning_rate=0.05,
                    min_samples_split=10,
                    min_samples_leaf=4
                )
            }
            
            # Train and evaluate each model
            for model_name, model in self.models.items():
                # Use scaled data for LinearRegression, original for tree-based
                if model_name == 'LinearRegression':
                    X_train_use = self.X_train_scaled
                    X_test_use = self.X_test_scaled
                else:
                    X_train_use = self.X_train
                    X_test_use = self.X_test
                
                # Train
                model.fit(X_train_use, self.y_train)
                
                # Predict on test set
                y_pred = model.predict(X_test_use)
                
                # Calculate metrics
                mae = mean_absolute_error(self.y_test, y_pred)
                rmse = np.sqrt(mean_squared_error(self.y_test, y_pred))
                r2 = r2_score(self.y_test, y_pred)
                
                # Cross-validation score on training data
                cv_scores = cross_val_score(
                    model, X_train_use, self.y_train, 
                    cv=min(5, len(self.X_train) // 2), 
                    scoring='neg_mean_squared_error'
                )
                cv_rmse = np.sqrt(-cv_scores.mean())
                
                self.evaluation_results[model_name] = {
                    'mae': mae,
                    'rmse': rmse,
                    'r2_score': r2,
                    'cv_rmse': cv_rmse
                }
            
            # Select best model based on RMSE (excluding baseline)
            best_model_name = min(
                [m for m in self.evaluation_results.keys() if m != 'DummyRegressor'],
                key=lambda x: self.evaluation_results[x]['rmse']
            )
            
            self.best_model_name = best_model_name
            self.best_model = self.models[best_model_name]
            
            return True, f"Successfully trained {len(self.models)} models. Best model: {best_model_name} (RMSE: {self.evaluation_results[best_model_name]['rmse']:.4f})"
        
        except Exception as e:
            return False, f"Error training models: {str(e)}"
    
    def predict_cgpa(self, student_data: Dict) -> Tuple[bool, str, Optional[float]]:
        """
        Predict CGPA for a student
        
        Args:
            student_data: Dictionary with student features
        
        Returns:
            Tuple of (success: bool, message: str, predicted_cgpa: Optional[float])
        """
        try:
            if self.best_model is None:
                return False, "Model not trained. Call train_models() first.", None
            
            # Create feature vector with base features
            base_features = {}
            required_base = ['Attendance_Percentage', 'Study_Hours_Per_Day', 'Previous_CGPA',
                           'Assignment_Score', 'Quiz_Score', 'Assessment_Score',
                           'Midterm_Score', 'Final_Score', 'Department', 'Semester']
            
            for feature in required_base:
                if feature in student_data:
                    base_features[feature] = student_data[feature]
            
            # Create DataFrame
            X_pred = pd.DataFrame([base_features])
            
            # Feature engineering (same as in prepare_data)
            score_columns = ['Assignment_Score', 'Quiz_Score', 'Assessment_Score', 
                           'Midterm_Score', 'Final_Score']
            available_scores = [col for col in score_columns if col in X_pred.columns]
            
            if len(available_scores) > 0:
                X_pred['Average_Score'] = X_pred[available_scores].mean(axis=1)
                
                # Weighted average
                if all(col in X_pred.columns for col in ['Midterm_Score', 'Final_Score']):
                    weights = []
                    if 'Assignment_Score' in X_pred.columns:
                        weights.append(0.1)
                    if 'Quiz_Score' in X_pred.columns:
                        weights.append(0.1)
                    if 'Assessment_Score' in X_pred.columns:
                        weights.append(0.15)
                    if 'Midterm_Score' in X_pred.columns:
                        weights.append(0.25)
                    if 'Final_Score' in X_pred.columns:
                        weights.append(0.4)
                    
                    weight_sum = sum(weights)
                    weights = [w/weight_sum for w in weights]
                    
                    weighted_scores = sum(X_pred[col].iloc[0] * w for col, w in zip(available_scores, weights))
                    X_pred['Weighted_Score'] = weighted_scores
            
            # Performance change
            if 'Previous_CGPA' in X_pred.columns and 'Average_Score' in X_pred.columns:
                previous_percentage = (X_pred['Previous_CGPA'] / 4.0) * 100
                X_pred['Performance_Change'] = X_pred['Average_Score'] - previous_percentage
            
            # Attendance-Study interaction
            if 'Attendance_Percentage' in X_pred.columns and 'Study_Hours_Per_Day' in X_pred.columns:
                X_pred['Attendance_Study_Ratio'] = X_pred['Attendance_Percentage'] / (X_pred['Study_Hours_Per_Day'] + 1)
            
            # Encode categorical features
            for cat_feature in config.CATEGORICAL_FEATURES:
                if cat_feature in X_pred.columns:
                    if cat_feature in self.label_encoders:
                        value = str(X_pred[cat_feature].iloc[0])
                        if value in self.label_encoders[cat_feature].classes_:
                            X_pred[cat_feature] = self.label_encoders[cat_feature].transform([value])
                        else:
                            # Use most common class for unknown categories
                            X_pred[cat_feature] = 0
            
            # Ensure all feature columns are present in the correct order
            for col in self.feature_columns:
                if col not in X_pred.columns:
                    X_pred[col] = 0  # Default value for missing engineered features
            
            X_pred = X_pred[self.feature_columns]
            
            # Scale if needed (for LinearRegression)
            if self.best_model_name == 'LinearRegression' and self.scaler is not None:
                X_pred_use = self.scaler.transform(X_pred)
            else:
                X_pred_use = X_pred
            
            # Predict
            prediction = self.best_model.predict(X_pred_use)[0]
            
            # Clip to valid CGPA range
            prediction = np.clip(prediction, config.CGPA_MIN, config.CGPA_MAX)
            
            return True, "Prediction successful", float(prediction)
        
        except Exception as e:
            return False, f"Error making prediction: {str(e)}", None
    
    def get_evaluation_report(self) -> str:
        """
        Get a formatted evaluation report for all models
        
        Returns:
            Formatted string with model comparison
        """
        if not self.evaluation_results:
            return "No models have been trained yet."
        
        output = []
        output.append("=" * 70)
        output.append("MACHINE LEARNING MODEL EVALUATION REPORT")
        output.append("=" * 70)
        output.append("")
        output.append(f"Dataset Size: {len(self.df)} students")
        output.append(f"Training Set: {len(self.X_train)} students")
        output.append(f"Test Set: {len(self.X_test)} students")
        output.append(f"Features Used: {len(self.feature_columns)}")
        output.append(f"Target Variable: {config.TARGET_VARIABLE}")
        output.append("")
        
        output.append("-" * 70)
        output.append("MODEL COMPARISON")
        output.append("-" * 70)
        output.append(f"{'Model':<30} {'MAE':<10} {'RMSE':<10} {'R² Score':<10} {'CV RMSE':<10}")
        output.append("-" * 70)
        
        for model_name, metrics in self.evaluation_results.items():
            output.append(
                f"{model_name:<30} "
                f"{metrics['mae']:<10.4f} "
                f"{metrics['rmse']:<10.4f} "
                f"{metrics['r2_score']:<10.4f} "
                f"{metrics['cv_rmse']:<10.4f}"
            )
        
        output.append("-" * 70)
        output.append("")
        output.append(f"SELECTED MODEL: {self.best_model_name}")
        output.append("")
        
        # Best model details
        best_metrics = self.evaluation_results[self.best_model_name]
        output.append("Selected Model Performance:")
        output.append(f"  Mean Absolute Error (MAE): {best_metrics['mae']:.4f}")
        output.append(f"  Root Mean Squared Error (RMSE): {best_metrics['rmse']:.4f}")
        output.append(f"  R² Score: {best_metrics['r2_score']:.4f}")
        output.append(f"  Cross-Validation RMSE: {best_metrics['cv_rmse']:.4f}")
        output.append("")
        
        # Interpretation
        output.append("Interpretation:")
        output.append(f"  - On average, predictions are off by ±{best_metrics['mae']:.3f} CGPA points")
        output.append(f"  - The model explains {best_metrics['r2_score']*100:.1f}% of the variance in CGPA")
        output.append("")
        
        # Disclaimer
        output.append("=" * 70)
        output.append("IMPORTANT NOTES:")
        output.append("=" * 70)
        output.append("- This model is trained on SYNTHETIC data for educational purposes")
        output.append("- High accuracy on synthetic data does NOT guarantee real-world performance")
        output.append("- Predictions should be used as guidance, not as definitive assessments")
        output.append("- Model performance may differ significantly on real student data")
        output.append("=" * 70)
        
        return "\n".join(output)
    
    def save_model(self, filepath: Optional[Path] = None) -> Tuple[bool, str]:
        """
        Save the trained model and preprocessors
        
        Args:
            filepath: Path to save model (optional, uses default if not provided)
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            if self.best_model is None:
                return False, "No model to save. Train a model first."
            
            if filepath is None:
                config.create_directories()
                filepath = config.MODELS_DIR / "best_model.pkl"
            
            model_data = {
                'model': self.best_model,
                'model_name': self.best_model_name,
                'label_encoders': self.label_encoders,
                'feature_columns': self.feature_columns,
                'evaluation_results': self.evaluation_results
            }
            
            with open(filepath, 'wb') as f:
                pickle.dump(model_data, f)
            
            return True, f"Model saved successfully to {filepath}"
        
        except Exception as e:
            return False, f"Error saving model: {str(e)}"
    
    def load_model(self, filepath: Optional[Path] = None) -> Tuple[bool, str]:
        """
        Load a trained model
        
        Args:
            filepath: Path to load model from
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            if filepath is None:
                filepath = config.MODELS_DIR / "best_model.pkl"
            
            if not filepath.exists():
                return False, f"Model file not found: {filepath}"
            
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
            
            self.best_model = model_data['model']
            self.best_model_name = model_data['model_name']
            self.label_encoders = model_data['label_encoders']
            self.feature_columns = model_data['feature_columns']
            self.evaluation_results = model_data['evaluation_results']
            
            return True, f"Model loaded successfully from {filepath}"
        
        except Exception as e:
            return False, f"Error loading model: {str(e)}"


if __name__ == "__main__":
    # Test the ML engine
    from data_loader import load_student_data
    
    print("Testing MLEngine...")
    print("=" * 70)
    
    success, message, df = load_student_data()
    if success and df is not None:
        engine = MLEngine(df)
        
        # Prepare data
        success, msg = engine.prepare_data()
        print(f"Data Preparation: {msg}")
        
        if success:
            # Train models
            success, msg = engine.train_models()
            print(f"Model Training: {msg}")
            
            if success:
                # Display evaluation report
                print("\n")
                print(engine.get_evaluation_report())
    else:
        print(f"Cannot test ML engine: {message}")
