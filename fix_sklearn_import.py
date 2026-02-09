"""
Fix for sklearn ComplexWarning import issue with numpy 2.x
This should be imported before any sklearn imports
"""
import sys
import warnings

# Try to handle the ComplexWarning import issue
try:
    from numpy.core.numeric import ComplexWarning
except ImportError:
    # ComplexWarning was removed in numpy 2.0
    # Create a dummy warning class that inherits from Warning
    import numpy.core.numeric as numeric_module
    
    # Define ComplexWarning as a proper Warning subclass
    class ComplexWarning(Warning):
        """Warning for complex numbers"""
        pass
    
    # Monkey patch it into numpy.core.numeric
    numeric_module.ComplexWarning = ComplexWarning
    
    # Also try to patch it before sklearn imports it
    import sys
    if 'numpy.core.numeric' in sys.modules:
        sys.modules['numpy.core.numeric'].ComplexWarning = ComplexWarning

