# hermes-context-delta-receipt

## Français

Comparer les versions de contexte exportées pour une reprise Hermes.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m hermes_context_delta_receipt examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Comparer les versions de contexte exportées pour une reprise Hermes

### Limites

Vérifie des exports structurés. L’hôte Hermes et les modèles ne sont pas exécutés.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Compare exported context revisions for a Hermes resume.

Synthetic data; no network access or secret required.

```sh
python -m hermes_context_delta_receipt examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Compare exported context revisions for a Hermes resume

### Limits

Checks structured exports. Does not run the Hermes host or models.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Comparar revisiones de contexto exportadas para reanudar Hermes.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m hermes_context_delta_receipt examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Comparar revisiones de contexto exportadas para reanudar Hermes

### Límites

Verifica exportaciones estructuradas. No ejecuta el host Hermes ni modelos.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://hermes-agent.nousresearch.com/docs/developer-guide/plugins
