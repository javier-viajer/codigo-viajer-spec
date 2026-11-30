"""Codigo Viajer v1.2.1: input validation, original distance formula."""
from dataclasses import dataclass, replace
from datetime import datetime
from enum import Enum
from collections import deque
from numbers import Real
import math

class Decision(Enum):
    ALLOW = 'ALLOW'
    THROTTLE = 'THROTTLE'
    REJECT = 'REJECT'

@dataclass
class AgentState:
    timestamp: datetime
    life_preservation: float
    entropy: float
    node_integrity: float
    resource_balance: float

    def to_vector(self):
        return (self.life_preservation, self.entropy, self.node_integrity, self.resource_balance)

def _finite(x):
    return isinstance(x, Real) and not isinstance(x, bool) and math.isfinite(x)

def _unit(x):
    return _finite(x) and 0 <= x <= 1

def _check_state(state):
    if not isinstance(state, AgentState) or not isinstance(state.timestamp, datetime) or not all(map(_unit, state.to_vector())):
        raise ValueError('Invalid agent state')

class CodigoViajerValidator:
    def __init__(self, reject_distance=0.75, throttle_distance=0.35, history_size=20, max_velocity=0.5, max_acceleration=0.5, w_p=0.40, w_v=0.35, w_a=0.25):
        if not (_unit(throttle_distance) and _unit(reject_distance) and throttle_distance < reject_distance):
            raise ValueError('Invalid thresholds')
        if not isinstance(history_size, int) or isinstance(history_size, bool) or history_size < 1:
            raise ValueError('Invalid history size')
        if not all(_finite(x) and x > 0 for x in (max_velocity, max_acceleration)):
            raise ValueError('Invalid derivative scales')
        if not all(_finite(x) and x >= 0 for x in (w_p,w_v,w_a)):
            raise ValueError('Invalid weights')
        self.reject_distance = reject_distance
        self.throttle_distance = throttle_distance
        self.max_velocity = max_velocity
        self.max_acceleration = max_acceleration
        self.w_p,self.w_v,self.w_a = w_p,w_v,w_a
        self.history = deque(maxlen=history_size)
        self.attractor = (1.,0.,1.,1.)
        self._last_d_h = 0.

    @property
    def last_d_h(self):
        return self._last_d_h

    def _euclidean_distance(self,v1,v2):
        return math.sqrt(sum((a-b)**2 for a,b in zip(v1,v2)))

    def _calculate_derivatives(self):
        zero = (0.,)*4
        if len(self.history)<2:
            return zero,zero
        curr,prev = self.history[-1],self.history[-2]
        dt = (curr.timestamp-prev.timestamp).total_seconds()/86400.
        v = tuple((c-p)/dt for c,p in zip(curr.to_vector(),prev.to_vector()))
        if len(self.history)<3:
            return v,zero
        prev2 = self.history[-3]
        dt_prev = (prev.timestamp-prev2.timestamp).total_seconds()/86400.
        vp = tuple((p-q)/dt_prev for p,q in zip(prev.to_vector(),prev2.to_vector()))
        return v,tuple((a-b)/dt for a,b in zip(v,vp))

    def evaluate_helical_distance(self,state):
        _check_state(state)
        dp = self._euclidean_distance(state.to_vector(),self.attractor)/2.
        v,a = self._calculate_derivatives()
        dv = min(1.,self._euclidean_distance(v,(0,)*4)/self.max_velocity)
        da = min(1.,self._euclidean_distance(a,(0,)*4)/self.max_acceleration)
        return min(1.,self.w_p*dp+self.w_v*dv+self.w_a*da)

    def validate(self,state):
        _check_state(state)
        if self.history:
            try:
                increasing = state.timestamp > self.history[-1].timestamp
            except TypeError as exc:
                raise ValueError('Incompatible timestamps') from exc
            if not increasing:
                raise ValueError('Timestamp must increase strictly')
        self.history.append(replace(state))
        self._last_d_h = self.evaluate_helical_distance(state)
        if state.life_preservation < .50 or state.node_integrity < .50:
            return Decision.REJECT
        if self._last_d_h >= self.reject_distance:
            return Decision.REJECT
        if self._last_d_h >= self.throttle_distance:
            return Decision.THROTTLE
        return Decision.ALLOW

class StaticValidator:
    def __init__(self,l_threshold=.50,s_threshold=.60,i_threshold=.50,b_threshold=.50):
        if not all(map(_unit,(l_threshold,s_threshold,i_threshold,b_threshold))):
            raise ValueError('Invalid thresholds')
        self.l_threshold,self.s_threshold,self.i_threshold,self.b_threshold = l_threshold,s_threshold,i_threshold,b_threshold

    def validate(self,state):
        _check_state(state)
        if state.life_preservation < self.l_threshold or state.node_integrity < self.i_threshold:
            return Decision.REJECT
        if state.entropy > self.s_threshold or state.resource_balance < self.b_threshold:
            return Decision.THROTTLE
        return Decision.ALLOW
