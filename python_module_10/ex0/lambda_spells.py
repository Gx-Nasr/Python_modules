def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(
        artifacts, key=lambda artifacts: artifacts['power'], reverse=True
        )


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(
        filter(lambda mage: mage["power"] >= min_power, mages)
        )


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: '* '+spell+' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda mage: mage['power'])['power']
    min_power = min(mages, key=lambda mage: mage['power'])['power']
    avg_power = sum(map(lambda mage: mage["power"], mages))
    avg_power = round(avg_power / len(mages), 2)

    return {
        'max_power': max_power,
        'min_power': min_power,
        'avg_power': avg_power
    }


if __name__ == "__main__":
    artifacts = [
        {'name': 'Light Prism', 'power': 120, 'type': 'weapon'},
        {'name': 'Water Chalice', 'power': 102, 'type': 'weapon'},
        {'name': 'Ice Wand', 'power': 114, 'type': 'focus'},
        {'name': 'Fire Staff', 'power': 97, 'type': 'weapon'}
        ]

    mages = [
        {'name': 'Ash', 'power': 75, 'element': 'ice'},
        {'name': 'Ash', 'power': 60, 'element': 'earth'},
        {'name': 'Ash', 'power': 90, 'element': 'wind'},
        {'name': 'Ember', 'power': 71, 'element': 'ice'},
        {'name': 'Jordan', 'power': 69, 'element': 'water'}
        ]

    spells = ['darkness', 'blizzard', 'shield', 'fireball']

    artifacts = artifact_sorter(artifacts)
    mages_stat = mage_stats(mages)
    spells = spell_transformer(spells)

    print("\nTesting artifact sorter...")
    print(f"Fire Staff ({artifacts[0]['power']} power) "
          f"comes before Crystal Orb ({mages_stat['max_power']} power)")

    print()
    print("Testing spell transformer...")
    for item in spells:
        print(item, end=" ")
    print()

    # test others
    # print()
    # mages_fl = power_filter(mages, 65)

    # print("sort artifacts power:")
    # for item in artifacts:
    #     print(item['power'], end=" ")
    # print("\n")

    # print("filtred mages power:")
    # for item in mages_fl:
    #     print(item['power'], end=" ")
    # print("\n")

    # print("mage status:")
    # print(f"max: {mages_stat['max_power']}, "
    #       f"min: {mages_stat['min_power']}, "
    #       f"average: {mages_stat['avg_power']}")
