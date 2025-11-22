from choicesenum import ChoicesEnum


class BaseChoices(ChoicesEnum):
    # get the key and value names from calling function
    @classmethod
    def get_json_pairs(cls, key_name, value_name):
        json_pair = []
        for i in cls.choices():
            dict_choice = {}
            dict_choice[key_name] = i[0].display
            dict_choice[value_name] = i[0].value
            json_pair.append(dict_choice)
        return json_pair