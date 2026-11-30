from datetime import datetime,timedelta
import pytest
from validator import *

def state(t=0):
    return AgentState(datetime(2026,1,1)+timedelta(days=t),1.,0.,1.,1.)

@pytest.mark.parametrize('cls',[CodigoViajerValidator,StaticValidator])
@pytest.mark.parametrize('field',['life_preservation','entropy','node_integrity','resource_balance'])
@pytest.mark.parametrize('value',[float('nan'),float('inf'),float('-inf'),-.01,1.01])
def test_invalid(cls,field,value):
    v=cls(); s=state(); setattr(s,field,value)
    with pytest.raises(ValueError): v.validate(s)
    if hasattr(v,'history'): assert not v.history

@pytest.mark.parametrize('kwargs',[{'max_velocity':0},{'max_acceleration':0},{'max_velocity':-1},{'max_acceleration':-1},{'history_size':0},{'throttle_distance':.8,'reject_distance':.3},{'w_p':-.4},{'w_p':float('nan')}])
def test_config(kwargs):
    with pytest.raises(ValueError): CodigoViajerValidator(**kwargs)

@pytest.mark.parametrize('t',[0,-1])
def test_time(t):
    v=CodigoViajerValidator(); v.validate(state()); before=tuple(v.history)
    with pytest.raises(ValueError): v.validate(state(t))
    assert tuple(v.history)==before and v.last_d_h==0

def test_copy():
    v=CodigoViajerValidator(); s=state(); v.validate(s); s.entropy=1
    assert v.history[0].entropy==0

def test_formula():
    v=CodigoViajerValidator(); v.validate(state()); s=state(1); s.entropy=.8
    assert v.validate(s)==Decision.THROTTLE
    assert v.last_d_h==pytest.approx(.51)
