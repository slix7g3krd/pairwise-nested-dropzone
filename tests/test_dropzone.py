import pytest
import web.dropzone as mod

CASES = [
    ("ndz_innermost_highlight", (1,)),
    ("ndz_counter_balance", (1,)),
    ("ndz_type_validate", (1,)),
    ("ndz_mask_zero", (1,)),
    ("ndz_prevent_default", (1,)),
    ("ndz_drop_owner", (1,)),
    ("load_dropzone", (1,)),
    ("build_dropzone", (1,)),
    ("render_dropzone", (1,)),
    ("validate_dropzone", (1,)),
    ("metrics_dropzone", (1,)),
    ("audit_dropzone", (1,)),
    ("fallback_dropzone", (1,)),
    ("determinism_dropzone", (1,)),
    ("replay_dropzone", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
