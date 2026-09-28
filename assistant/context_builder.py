def build_context(module_name, inputs=None, result=None):
    """
    Build context from an Analytics Hub module.

    Parameters:
        module_name: Name of the module.
        inputs: User inputs used for prediction.
        result: Prediction/result produced by the module.
    """

    context = {
        "module": module_name,
        "inputs": inputs or {},
        "result": result,
    }

    return context