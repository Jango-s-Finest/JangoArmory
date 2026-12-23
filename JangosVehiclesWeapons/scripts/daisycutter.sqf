if (!isserver) exitWith{};
private _bomb = _this select 0;
private _pos = [0, 0, 0];
private _radius = _this select 1;

// This loop keeps checking if the bomb is still alive
while {alive _bomb} do {
	_pos = getPosASL _bomb;
    sleep 0.1;  // Wait for half a second before checking again
};

private _foliage = nearestTerrainObjects [_pos, ["TREE", "SMALL TREE", "BUSH"], _radius];

// Oculta cada objeto encontrado globalmente
{
    _x hideObjectGlobal true;
} forEach _foliage;