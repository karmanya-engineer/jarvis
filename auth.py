@router.post("/chat/stream")
async def stream_chat(request: ChatRequest, user_id: str = Depends(authenticate)):
    """Enhanced streaming with voice profile validation"""
    # Validate voice profile
    valid_profiles = ['default', 'warm', 'professional', 'custom']
    voice_profile = request.context.get('voice_profile', 'default')
    if voice_profile not in valid_profiles:
        raise HTTPException(status_code=400, detail="Invalid voice profile")
    
    # Check for custom parameters
    if voice_profile == 'custom':
        custom_params = request.context.get('voice_parameters', {})
        if not all(k in custom_params for k in ['speed', 'pitch', 'volume']):
            raise HTTPException(status_code=400, detail="Missing custom voice parameters")
    
    # Rest of the existing implementation...