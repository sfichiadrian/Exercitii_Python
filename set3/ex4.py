def build_xml_element(tag, content, **attributes):
    result = "<" + tag

    for key in attributes:
        xml_key = key

        if xml_key.startswith("_"):
            xml_key = xml_key[1:]

        result = result + " " + xml_key + '="' + str(attributes[key]) + '"'

    result = result + ">"
    result = result + content
    result = result + "</" + tag + ">"

    return result


print(
    build_xml_element(
        "a",
        "Hello there",
        href="http://python.org",
        _class="my-link",
        id="someid"
    )
)