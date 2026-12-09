ROLE_ACTIONS = {'agent': frozenset({'capture','read'}), 'reviewer': frozenset({'review','read'}), 'municipal_admin': frozenset({'read','manage_agents'})}

def allowed(role: str, action: str, actor_commune: str, resource_commune: str) -> bool:
    return bool(actor_commune and resource_commune and actor_commune == resource_commune and action in ROLE_ACTIONS.get(role, ()))
