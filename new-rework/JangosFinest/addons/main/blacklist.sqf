if (hasInterface) then{
	["CBA_settingsInitialized", {
		[{
            !isNull (call BIS_fnc_displayMission)
        }, {
            if (
                serverName != "104th Wolfpack Battalion Campaign Server" &&
                serverName != "104th Wolfpack Battalion Training Server"
            ) exitWith {};
			if (
                isClass(configFile >> 'CfgPatches' >> 'PA_arsenal') ||
                isClass(configFile >> 'CfgPatches' >> 'ATPC_AdvancedCamera') ||
                isClass(configFile >> 'CfgPatches' >> 'WBK_TwoWeaponsOnBack') ||
                isClass(configFile >> 'CfgPatches' >> 'Kill_Confirmed') ||
                isClass(configFile >> 'CfgPatches' >> 'real_fix_3rd_person_view') ||
                isClass(configFile >> 'CfgPatches' >> 'Repentz_ThirdPerson') ||
                isClass(configFile >> 'CfgPatches' >> 'ASAAYU_GROUP_MARKERS') ||
                isClass(configFile >> 'CfgPatches' >> '3rdView') ||
                isClass(configFile >> 'CfgPatches' >> 'hc2_main') ||
                isClass(configFile >> 'CfgPatches' >> 'WBK_GrenadeIndicatorMod')
			)then{
				endMission 'blacklistedmod';
			};
        }] call CBA_fnc_waitUntilAndExecute;
	}] call CBA_fnc_addEventHandler;
};
