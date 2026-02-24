from typing import Any, Dict, Optional, List, Type
from pydantic import BaseModel, Field


class NormalizedFile(BaseModel):
    """
    Represents a normalized file with various extracted components.
    """
    type : str
    text : Optional[str] = None
    tables : List[Any] = Field(default_factory=list)
    metadata : Dict[str, Any] = Field(default_factory=dict)
    images : List[Any] = Field(default_factory=list)
    
    
    

class ImageArtifact(BaseModel):
    """
    Represents an extracted image reference.
    No pixels, only metadata.
    """
    path: str
    width: int
    height: int
    mode: str