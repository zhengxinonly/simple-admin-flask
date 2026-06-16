from copy import deepcopy


def build_tree_table(items, sort_key="sort"):
    """从 ORM 对象列表构建树状表格数据（支持 3 层嵌套）

    Args:
        items: ORM 对象列表，每个对象需有 as_json() 方法和 children 属性
        sort_key: 排序字段名

    Returns:
        树状结构的字典列表
    """
    ret = []
    for item in items:
        data = item.as_json()
        data["children"] = []
        for child in item.children:
            child_data = child.as_json()
            if child.children:
                child_data["children"] = [
                    sub_child.as_json() for sub_child in child.children
                ]
                child_data["children"].sort(key=lambda x: x[sort_key])
                child_data["isParent"] = True

            data["children"].append(child_data)
            data["isParent"] = True
        data["children"].sort(key=lambda x: x[sort_key])
        ret.append(data)
    ret.sort(key=lambda x: x[sort_key])
    return ret


def build_tree_from_flat_list(flat_list, sort_key="sort"):
    """从扁平的字典列表构建树形结构（通过 id/pid 关系）

    Args:
        flat_list: 扁平字典列表，每个元素需包含 id 和 pid 字段
        sort_key: 排序字段名

    Returns:
        树形结构的字典列表
    """
    flat_list.sort(key=lambda item: (item["pid"], item["id"]), reverse=True)
    tree_dict = {}
    for item in flat_list:
        if item["id"] in tree_dict:
            item["children"] = deepcopy(tree_dict[item["id"]])
            item["children"].sort(key=lambda x: x[sort_key])
            del tree_dict[item["id"]]

        if item["pid"] not in tree_dict:
            tree_dict[item["pid"]] = [item]
        else:
            tree_dict[item["pid"]].append(item)

    data = tree_dict.get(0, [])
    data.sort(key=lambda item: item[sort_key])
    return data
