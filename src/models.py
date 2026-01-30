"""
Modelo de Regresión Logística para predecir positividad en alcohol

Clase AlcoholLogisticModel que implementa un modelo de Regresión Logística
para predecir si una persona implicada en un accidente de tráfico dará
positivo en alcohol.
"""

import pandas as pd
import numpy as np
import pickle
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


class AlcoholLogisticModel:
    """
    Modelo de Regresión Logística para predecir positividad en alcohol.
    """
    
    def __init__(self, random_state=42, max_iter=1000, penalty='l2', C=10.0, solver='lbfgs', class_weight='balanced'):
        """
        Inicializa el modelo con los hiperparámetros especificados.
        
        Args:
            random_state: Semilla para reproducibilidad
            max_iter: Número máximo de iteraciones
            penalty: Tipo de regularización
            C: Inverso de la fuerza de regularización
            solver: Algoritmo de optimización
            class_weight: Pesos asociados a las clases
        """
        self.random_state = random_state
        self.max_iter = max_iter
        self.penalty = penalty
        self.C = C
        self.solver = solver
        self.class_weight = class_weight
        
        self.model = LogisticRegression(
            random_state=random_state,
            max_iter=max_iter,
            penalty=penalty,
            C=C,
            solver=solver,
            class_weight=class_weight
        )
        
        self.is_fitted = False
    
    
    def fit(self, X_train, y_train):
        """
        Entrena el modelo de Regresión Logística.
        
        Args:
            X_train: Features de entrenamiento
            y_train: Variable objetivo de entrenamiento (0 o 1)
        
        Returns:
            self
        """
        self.model.fit(X_train, y_train)
        self.is_fitted = True
        return self
    
    
    def predict(self, X_test):
        """
        Realiza predicciones sobre datos de test.
        
        Args:
            X_test: Features de test
        
        Returns:
            Array con predicciones binarias (0 o 1)
        """
        if not self.is_fitted:
            raise ValueError("El modelo no ha sido entrenado. Llama a fit() primero.")
        
        return self.model.predict(X_test)
    
    
    def evaluate(self, X_test, y_test):
        """
        Evalúa el modelo y calcula métricas de rendimiento.
        
        Args:
            X_test: Features de test
            y_test: Variable objetivo de test
        
        Returns:
            Diccionario con métricas: accuracy, precision, recall, f1_score
        """
        if not self.is_fitted:
            raise ValueError("El modelo no ha sido entrenado. Llama a fit() primero.")
        
        y_pred = self.predict(X_test)
        
        # Calcular métricas
        metrics = {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, zero_division=0),
            'recall': recall_score(y_test, y_pred, zero_division=0),
            'f1_score': f1_score(y_test, y_pred, zero_division=0)
        }
        
        # Matriz de confusión
        cm = confusion_matrix(y_test, y_pred)
        
        # Mostrar resultados
        print("MÉTRICAS DE RENDIMIENTO:")
        print(f"  Accuracy:  {metrics['accuracy']:.4f}")
        print(f"  Precision: {metrics['precision']:.4f}")
        print(f"  Recall:    {metrics['recall']:.4f}")
        print(f"  F1-Score:  {metrics['f1_score']:.4f}")
        
        print("\nMATRIZ DE CONFUSIÓN:")
        print(f"                 Predicho")
        print(f"                 Neg    Pos")
        print(f"Real   Neg      {cm[0,0]:5d}  {cm[0,1]:5d}")
        print(f"       Pos      {cm[1,0]:5d}  {cm[1,1]:5d}")
        
        print("\nREPORTE DE CLASIFICACIÓN:")
        print(classification_report(y_test, y_pred, target_names=['Negativo', 'Positivo']))
        
        return metrics
    
    
    def save_model(self, filepath):
        """
        Guarda el modelo entrenado en un archivo.
        
        Args:
            filepath: Ruta donde guardar el modelo
        """
        if not self.is_fitted:
            raise ValueError("El modelo no ha sido entrenado. Llama a fit() primero.")
        
        model_data = {
            'model': self.model,
            'random_state': self.random_state,
            'hyperparameters': {
                'max_iter': self.max_iter,
                'penalty': self.penalty,
                'C': self.C,
                'solver': self.solver,
                'class_weight': self.class_weight
            }
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    
    @classmethod
    def load_model(cls, filepath):
        """
        Carga un modelo previamente guardado.
        
        Args:
            filepath: Ruta del archivo del modelo
        
        Returns:
            Instancia de AlcoholLogisticModel con el modelo cargado
        """
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        hyperparams = model_data.get('hyperparameters', {})
        instance = cls(**hyperparams)
        instance.model = model_data['model']
        instance.is_fitted = True
        
        return instance


# Testing con datos inventados
if __name__ == "__main__":
    from sklearn.model_selection import train_test_split
    
    # Crear datos de ejemplo
    np.random.seed(42)
    n_samples = 1000
    
    datos_ejemplo = pd.DataFrame({
        'tipo_accidente': np.random.choice([0, 1, 2], n_samples),
        'hora': np.random.randint(0, 24, n_samples),
        'sexo': np.random.choice([0, 1], n_samples),
        'edad': np.random.randint(18, 80, n_samples),
        'distrito': np.random.randint(1, 22, n_samples),
        'positiva_alcohol': np.random.choice([0, 1], n_samples, p=[0.85, 0.15])
    })
    
    # Separar features y target
    X = datos_ejemplo.drop('positiva_alcohol', axis=1)
    y = datos_ejemplo['positiva_alcohol']
    
    # Split 80-20
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Entrenar
    modelo = AlcoholLogisticModel(random_state=42)
    modelo.fit(X_train, y_train)
    
    # Evaluar
    metrics = modelo.evaluate(X_test, y_test)
    
    # Guardar
    modelo.save_model('modelo_test.pkl')
    
    # Cargar
    modelo_cargado = AlcoholLogisticModel.load_model('modelo_test.pkl')
    
    print("\n✓ Test completado")
